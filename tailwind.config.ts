import type { Config } from 'tailwindcss'

export default {
  content: ['./index.html', './src/**/*.{vue,ts}', './.storybook/**/*.{ts,html}'],
  theme: {
    extend: {
      colors: {
        paper: '#f4f3ec',
        surface: '#fbfaf6',
        line: { DEFAULT: '#d5d8cc', strong: '#7f8c82' },
        ink: { DEFAULT: '#14211c', soft: '#46564f' },
        plum: {
          50: '#f1edf9',
          100: '#ddd3f3',
          600: '#6b46c1',
          700: '#563399',
          800: '#3a2668',
          900: '#2a1a4f',
        },
        mint: { DEFAULT: '#34d399', soft: '#ecfdf5', line: '#6ee7b7', deep: '#065f46' },
        danger: { DEFAULT: '#a8261c', soft: '#fbeae7' },
      },
      fontFamily: {
        sans: [
          '"Hanken Grotesk Variable"',
          'ui-sans-serif',
          'system-ui',
          '-apple-system',
          '"Segoe UI"',
          'sans-serif',
        ],
      },
      boxShadow: {
        panel: '0 18px 40px -22px rgba(42, 26, 79, 0.55)',
        bar: '0 -10px 30px -14px rgba(42, 26, 79, 0.5)',
        dialog: '0 28px 70px -24px rgba(20, 33, 28, 0.55)',
      },
    },
  },
  plugins: [],
} satisfies Config
