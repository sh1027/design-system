/**
 * Kimono Vivid 1.0.0 - generated from ../kimono-vivid.json.
 * Applies theme colors to every master in the current presentation.
 * https://developers.google.com/apps-script/reference/slides/color-scheme
 *
 * @OnlyCurrentDoc
 */

const KIMONO_VIVID_THEME_ = Object.freeze({
  DARK1: "#202020", // neutral.900
  LIGHT1: "#FFFFFF", // neutral.white
  DARK2: "#666666", // neutral.700
  LIGHT2: "#F4F1E9", // near_neutral.warm
  ACCENT1: "#2F7DC1", // blue.500
  ACCENT2: "#E2421F", // red.500
  ACCENT3: "#96B332", // yellow_green.500
  ACCENT4: "#F8B400", // gold.500
  ACCENT5: "#B168A8", // purple.500
  ACCENT6: "#E86B79", // coral.500
  HYPERLINK: "#17466F", // blue.700
  FOLLOWED_HYPERLINK: "#663960", // purple.700
});

/**
 * Run from Google Slides > Extensions > Apps Script.
 * Theme-linked content follows these colors; explicit RGB fills stay fixed.
 * Use the stored 600/700 tones manually for lines/text as described in README.
 *
 * @return {number} The number of masters updated.
 */
function applyKimonoVividTheme() {
  const presentation = SlidesApp.getActivePresentation();
  if (presentation === null) {
    throw new Error("Open this script from Google Slides: Extensions > Apps Script.");
  }

  // Validate all enum names and colors before making any theme changes.
  const entries = Object.entries(KIMONO_VIVID_THEME_).map(([name, hex]) => {
    const type = SlidesApp.ThemeColorType[name];
    if (type === undefined || type === null) {
      throw new Error("Unsupported theme color type: " + name);
    }
    if (!/^#[0-9A-F]{6}$/.test(hex)) {
      throw new Error("Invalid Kimono Vivid HEX color: " + name);
    }
    return {type: type, hex: hex};
  });

  const masters = presentation.getMasters();
  if (masters.length === 0) {
    throw new Error("The active presentation has no slide masters.");
  }
  // Resolve every master before the first write. This is not a transaction.
  const schemes = masters.map(master => master.getColorScheme());
  schemes.forEach(scheme => {
    entries.forEach(entry => scheme.setConcreteColor(entry.type, entry.hex));
  });
  Logger.log("Kimono Vivid 1.0.0: updated %s master(s).", masters.length);
  return masters.length;
}
