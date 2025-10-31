// i18n.js (very small)
import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';

const resources = {
  en: { translation: { "select_district": "Select District", "overview": "Overview", "compare": "Compare", "latest_month": "Latest Month", "listen": "Listen" } },
  mr: { translation: { "select_district": "जिल्हा निवडा", "overview": "एकूण माहिती", "compare": "तुलना", "latest_month": "ताजा महिना", "listen": "ऐका" } }
};

i18n.use(initReactI18next).init({
  resources,
  lng: "mr",
  fallbackLng: "en",
  interpolation: { escapeValue: false }
});

export default i18n;
