import React, { useState, useEffect } from 'react';
import './i18n';
import DistrictSelector from './components/DistrictSelector';
import OverviewCard from './components/OverviewCard';
import axios from 'axios';
import { useTranslation } from 'react-i18next';

function App() {
  const [selected, setSelected] = useState(null);
  const [snapshot, setSnapshot] = useState(null);
  const { t, i18n } = useTranslation();

  useEffect(() => {
    if (selected) {
      axios.get(`/api/performance?district_code=${selected.district_code}`).then(r => {
        const arr = r.data;
        setSnapshot(arr && arr.length ? arr[0] : null); // latest
      }).catch(console.error);
    }
  }, [selected]);

  const speak = () => {
    if (!snapshot) return;
    const utter = new SpeechSynthesisUtterance(`${selected.name_local || selected.name_en}. ${t("latest_month")}: ${snapshot.month}. Workdays: ${snapshot.metrics.summary?.workdays || snapshot.metrics.total_workdays || "unknown"}`);
    utter.lang = i18n.language === "mr" ? "mr-IN" : "en-IN";
    speechSynthesis.speak(utter);
  };

  return (
    <div style={{fontFamily:"sans-serif"}}>
      <header style={{display:"flex", justifyContent:"space-between", padding:12, background:"#0b6", color:"#fff"}}>
        <div style={{fontSize:20}}>Our Voice, Our Rights</div>
        <div>
          <button onClick={() => i18n.changeLanguage(i18n.language === 'mr' ? 'en' : 'mr')} style={{marginRight:8}}>
            {i18n.language === 'mr' ? 'EN' : 'मराठी'}
          </button>
          <button onClick={speak}>{t("listen")}</button>
        </div>
      </header>

      <main style={{padding:12}}>
        <DistrictSelector onSelect={setSelected} />
        {selected && <div style={{padding:12}}>
          <h2 style={{fontSize:20}}>{selected.name_local || selected.name_en}</h2>
          <OverviewCard snapshot={snapshot} />
        </div>}
      </main>
    </div>
  );
}

export default App;
