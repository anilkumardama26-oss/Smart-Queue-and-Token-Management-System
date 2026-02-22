/** @type {import('tailwindcss').Config} */
export default {
    darkMode: 'class',
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                gov: {
                    blue: '#1e3a8a', // Deep Royal Blue
                    light: '#f3f4f6', // Light Grey
                    accent: '#fbbf24', // Subtle Gold
                }
            }
        },
    },
    plugins: [],
}
