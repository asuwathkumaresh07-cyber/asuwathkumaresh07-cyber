// Copy into Family Guard apps/child/test/, then run with flutter test.
// Renders the project's actual widgets with sample data; no cloud writes.
import 'dart:io';
import 'dart:ui' as ui;
import 'package:child/widgets/child_companion.dart';
import 'package:child/widgets/child_activity_chart.dart';
import 'package:flutter/material.dart';
import 'package:flutter/rendering.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:intl/date_symbol_data_local.dart';
import 'package:shared/shared.dart';
import 'package:shared_preferences/shared_preferences.dart';

const captureKey = ValueKey('profile-capture');

Widget frame(Widget child, String title) {
  final theme = AppPalette.theme();
  return RepaintBoundary(
      key: captureKey,
      child: MaterialApp(
          debugShowCheckedModeBanner: false,
          theme: theme.copyWith(
              textTheme: theme.textTheme.apply(fontFamily: 'ProfileUI'),
              appBarTheme: theme.appBarTheme.copyWith(
                  titleTextStyle: const TextStyle(fontFamily: 'ProfileUI', color: AppPalette.navy, fontSize: 21, fontWeight: FontWeight.w700))),
          home: Scaffold(
              appBar: AppBar(title: Text(title)),
              body: SingleChildScrollView(
                  child: Padding(padding: const EdgeInsets.all(16), child: child)))));
}

void main() {
  testWidgets('capture actual Family Guard widgets for the profile', (tester) async {
    SharedPreferences.setMockInitialValues({});
    tester.view.physicalSize = const Size(390, 820);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.resetPhysicalSize);
    addTearDown(tester.view.resetDevicePixelRatio);
    await initializeDateFormatting();
    await tester.runAsync(() async {
      for (final entry in {
        'ProfileUI': 'C:/Windows/Fonts/segoeui.ttf',
        'MaterialIcons': 'C:/Users/Acer/flutter/bin/cache/artifacts/material_fonts/MaterialIcons-Regular.otf',
      }.entries) {
        final loader = FontLoader(entry.key)..addFont(File(entry.value).readAsBytes().then((b) => ByteData.sublistView(b)));
        await loader.load();
      }
    });
    final output = Directory(Platform.environment['PROFILE_CAPTURE_DIR']!);
    await tester.runAsync(() => output.create(recursive: true));
    int number = 0;
    Future<void> record(String scene, int count) async {
      for (var i = 0; i < count; i++) {
        await tester.pump(const Duration(milliseconds: 150));
        final boundary = tester.renderObject<RenderRepaintBoundary>(find.byKey(captureKey));
        await tester.runAsync(() async {
          final image = await boundary.toImage(pixelRatio: 1.5);
          final bytes = await image.toByteData(format: ui.ImageByteFormat.png);
          await File('${output.path}/${number.toString().padLeft(4, '0')}-$scene.png').writeAsBytes(bytes!.buffer.asUint8List());
          image.dispose();
        });
        number++;
      }
    }

    final now = DateTime.now();
    await tester.pumpWidget(frame(ChildCompanionCard(
        childId: 'profile-demo',
        tasks: [ChildTask(id: 'sample-task', familyId: 'sample-family', childId: 'profile-demo', title: 'Read a chapter', description: '', taskType: 'homework', dueAt: now.add(const Duration(hours: 1)), points: 5, status: 'assigned', createdAt: now, submissionPhotoPath: null, submissionNote: null)],
        vpnEnabled: true, permissionsReady: true, checkInDue: false,
        onTasks: () {}, onProtection: () {}, onPermissions: () {}, onCheckIn: () {}), 'Family Guard'));
    await tester.pump(const Duration(milliseconds: 500));
    await tester.runAsync(() => precacheImage(const AssetImage('assets/pets/friends/hamster.webp'), tester.element(find.byType(ChildCompanionCard))));
    await record('companion', 16);
    await tester.ensureVisible(find.text('Learning quest'));
    await tester.tap(find.text('Learning quest'));
    await record('learning', 16);
    final context = tester.element(find.byType(ChildCompanionCard));
    Navigator.of(context).pop();
    await tester.pump(const Duration(milliseconds: 400));
    await tester.ensureVisible(find.text('Focus timer'));
    await tester.tap(find.text('Focus timer'));
    await tester.pump(const Duration(milliseconds: 400));
    await record('focus', 16);
    // Remove active animation/timer widgets before showing the real activity chart.
    await tester.pumpWidget(const SizedBox());
    await tester.pump(const Duration(seconds: 1));
    final logs = <AppUsageLog>[];
    for (var day = 0; day < 7; day++) {
      final date = DateTime(now.year, now.month, now.day-day, 16);
      logs.add(AppUsageLog(id: 'sample-$day', childId: 'profile-demo', familyId: 'sample-family', packageName: 'org.example.reading', appLabel: 'Reading', startedAt: date, endedAt: date.add(Duration(minutes: 20+day*5)), durationSeconds: (20+day*5)*60));
    }
    await tester.pumpWidget(frame(ChildActivityChart(logs: logs), 'Screen time'));
    await tester.pump(const Duration(milliseconds: 500));
    await record('activity', 16);
    await tester.tap(find.text('Hourly').first);
    await record('hourly', 16);
    await tester.pumpWidget(const SizedBox());
    await tester.pump(const Duration(seconds: 1));
    expect(tester.takeException(), isNull);
  });
}
