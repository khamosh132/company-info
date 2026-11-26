// UHK Studios brand colours for Flutter apps.
// Copy into lib/brand/uhk_colors.dart, or reference this repo as a package later.
import 'package:flutter/material.dart';

class UhkColors {
  UhkColors._();

  static const navy = Color(0xFF141B3A);
  static const orange = Color(0xFFFF7A12);
  static const blue = Color(0xFF1E88FF);
  static const light = Color(0xFFF5F6FA);
  static const dark = Color(0xFF0A0F22);
  static const white = Color(0xFFFFFFFF);

  static const orangeGradient = LinearGradient(
    begin: Alignment.bottomLeft,
    end: Alignment.topRight,
    colors: [Color(0xFFFF5A00), Color(0xFFFFA81F)],
  );

  static const blueGradient = LinearGradient(
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
    colors: [Color(0xFF3BB8FF), Color(0xFF1D5FFF)],
  );
}
