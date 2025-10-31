// DistrictSelector.js
import React, { useEffect, useState } from "react";
import axios from "axios";
import { useTranslation } from 'react-i18next';

export default function DistrictSelector({ onSelect }) {
  const [districts, setDistricts] = useState([]);
  const { t } = useTranslation();

  useEffect(() => {
    axios.get("/api/districts").then(r => setDistricts(r.data)).catch(e => console.error(e));
  }, []);

  return (
    <div style={{ padding:20 }}>
      <h2 style={{fontSize:24}}>{t("select_district")}</h2>
      <div style={{display:"grid", gridTemplateColumns: "1fr 1fr", gap:10}}>
        {districts.map(d => (
          <button key={d.id} onClick={() => onSelect(d)} style={{padding:16, fontSize:18, borderRadius:10}}>
            <div style={{fontWeight:700}}>{d.name_local || d.name_en}</div>
            <small>{d.name_en}</small>
          </button>
        ))}
      </div>
    </div>
  );
}
