module.exports = {
  darkMode: 'class',
  content: [
    "../../templates/**/*.html",
    "../../**/templates/**/*.html",
    "./src/**/*.html",
    "./src/**/*.js",
  ],
  theme: {
    extend: {
      colors: {
        primary: 'var(--primary)',
        secondary: 'var(--secondary)',
      },
    },
  },
  plugins: [],
};
