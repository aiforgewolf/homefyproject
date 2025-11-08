/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: "#7B9E89",
          light: "#9CB5A6",
          dark: "#5A7C67",
        },
        secondary: {
          DEFAULT: "#C89F8F",
          light: "#D9B5A8",
          dark: "#A67C6D",
        },
        accent: {
          amber: "#E8B563",
          "amber-light": "#F2CC8F",
          "amber-dark": "#C99849",
        },
        neutral: {
          "near-black": "#2C2C2C",
          charcoal: "#4A4A4A",
          "medium-gray": "#787878",
          "light-gray": "#C4C4C4",
          "pale-gray": "#E8E8E8",
          "off-white": "#F7F7F5",
          white: "#FFFFFF",
        },
        semantic: {
          success: "#6B9E7D",
          "success-bg": "#E8F4EB",
          error: "#D47B6A",
          "error-bg": "#FAE8E5",
          info: "#7A9BAE",
          "info-bg": "#E6EEF3",
          warning: "#E8B563",
          "warning-bg": "#F8F2E5",
        },
        category: {
          household: "#7B9E89",
          family: "#E8B563",
          finance: "#7A9BAE",
          health: "#B894A3",
          personal: "#9B8E6F",
        },
        text: {
          primary: "#2C2C2C",
          secondary: "#4A4A4A",
          tertiary: "#787878",
          disabled: "#C4C4C4",
          inverse: "#FFFFFF",
        },
        background: {
          app: "#F7F7F5",
          surface: "#FFFFFF",
          nested: "#F7F7F5",
        },
        border: {
          DEFAULT: "#E8E8E8",
          hover: "#C4C4C4",
          focus: "#7B9E89",
          error: "#D47B6A",
        },
      },
      fontFamily: {
        sans: ["Inter", "var(--font-inter)", "-apple-system", "BlinkMacSystemFont", "Segoe UI", "Roboto", "Helvetica Neue", "Arial", "sans-serif"],
      },
      fontSize: {
        // Mobile sizes (default)
        "h1-mobile": ["28px", { lineHeight: "34px", letterSpacing: "-0.02em", fontWeight: "700" }],
        "h2-mobile": ["22px", { lineHeight: "29px", letterSpacing: "-0.01em", fontWeight: "600" }],
        "h3-mobile": ["18px", { lineHeight: "25px", letterSpacing: "0", fontWeight: "600" }],
        "body-large-mobile": ["17px", { lineHeight: "26px", letterSpacing: "0", fontWeight: "400" }],
        "body-mobile": ["16px", { lineHeight: "24px", letterSpacing: "0", fontWeight: "400" }],
        "body-small-mobile": ["14px", { lineHeight: "21px", letterSpacing: "0", fontWeight: "400" }],
        "caption-mobile": ["13px", { lineHeight: "18px", letterSpacing: "0.01em", fontWeight: "500" }],
        "overline-mobile": ["12px", { lineHeight: "16px", letterSpacing: "0.08em", fontWeight: "600" }],
        // Desktop sizes
        "h1-desktop": ["36px", { lineHeight: "43px", letterSpacing: "-0.02em", fontWeight: "700" }],
        "h2-desktop": ["28px", { lineHeight: "36px", letterSpacing: "-0.01em", fontWeight: "600" }],
        "h3-desktop": ["22px", { lineHeight: "31px", letterSpacing: "0", fontWeight: "600" }],
      },
      spacing: {
        xs: "4px",
        sm: "8px",
        md: "12px",
        base: "16px",
        lg: "24px",
        xl: "32px",
        "2xl": "48px",
        "3xl": "64px",
      },
      borderRadius: {
        sm: "4px",
        DEFAULT: "8px",
        md: "12px",
        lg: "16px",
        xl: "24px",
        pill: "9999px",
      },
      boxShadow: {
        subtle: "0 1px 3px rgba(44, 44, 44, 0.08)",
        medium: "0 4px 12px rgba(44, 44, 44, 0.10)",
        heavy: "0 8px 24px rgba(44, 44, 44, 0.12)",
        colored: "0 4px 16px rgba(123, 158, 137, 0.20)",
      },
      screens: {
        mobile: "768px",
        tablet: "1024px",
        desktop: "1440px",
      },
    },
  },
  plugins: [],
};
