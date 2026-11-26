/**
 * wa-academic 1.0.0
 * Generated from ../wa-academic.json, platform_themes.google_slides.
 * Applies the 12 theme colors to every master in the current presentation.
 *
 * @OnlyCurrentDoc
 */

const WA_ACADEMIC_THEME_ = Object.freeze({
  DARK1: "#2C2C2C", // neutral.900
  LIGHT1: "#FFFFFF", // neutral.white
  DARK2: "#666666", // neutral.700
  LIGHT2: "#F4F1E9", // near_neutral.warm
  ACCENT1: "#0C528C", // blue.500
  ACCENT2: "#C34156", // red.500
  ACCENT3: "#A49106", // gold.500
  ACCENT4: "#008C8C", // teal.500
  ACCENT5: "#8582CC", // violet.500
  ACCENT6: "#327745", // green.500
  HYPERLINK: "#0C528C", // blue.500
  FOLLOWED_HYPERLINK: "#984F92", // magenta.500
});

/**
 * Run this function from the presentation's bound Apps Script project.
 * Theme-linked content follows the new colors. Explicit RGB fills do not.
 *
 * @return {number} Number of masters updated.
 */
function applyWaAcademicTheme() {
  const presentation = SlidesApp.getActivePresentation();
  if (presentation === null) {
    throw new Error("Open this script from Google Slides: Extensions > Apps Script.");
  }

  // Resolve every enum and validate every color before writing any theme values.
  const entries = Object.entries(WA_ACADEMIC_THEME_).map(([name, hex]) => {
    const type = SlidesApp.ThemeColorType[name];
    if (type === undefined || type === null) {
      throw new Error("Unsupported theme color type: " + name);
    }
    if (!/^#[0-9A-F]{6}$/.test(hex)) {
      throw new Error("Invalid wa-academic HEX color: " + name);
    }
    return {type: type, hex: hex};
  });

  const masters = presentation.getMasters();
  if (masters.length === 0) {
    throw new Error("The active presentation has no slide masters.");
  }
  masters.forEach(master => {
    const scheme = master.getColorScheme();
    entries.forEach(entry => {
      scheme.setConcreteColor(entry.type, entry.hex);
    });
  });

  Logger.log("wa-academic 1.0.0: updated %s master(s).", masters.length);
  return masters.length;
}
