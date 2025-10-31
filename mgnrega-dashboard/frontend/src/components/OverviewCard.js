// OverviewCard.js
import React from "react";
import { useTranslation } from 'react-i18next';

export default function OverviewCard({ snapshot }) {
  const { t } = useTranslation();
  if(!snapshot) return <div style={{padding:20}}>{t("latest_month")}: -</div>;
  const metrics = snapshot.metrics || {};
  // pick a couple metrics if exist; else show raw json (truncated)
  const summary = metrics.summary || {}; // if fetcher populates summary
  return (
    <div style={{padding:20}}>
      <h3 style={{fontSize:22}}>{t("overview")}</h3>
      <div style={{display:"flex", gap:12, flexWrap:"wrap"}}>
        <div style={{minWidth:200, padding:12, borderRadius:12, boxShadow:"0 2px 6px rgba(0,0,0,0.1)"}}>
          <div style={{fontSize:18}}>Work Provided</div>
          <div style={{fontSize:28, fontWeight:700}}>{summary.workdays || metrics.total_workdays || "-"}</div>
        </div>
        <div style={{minWidth:200, padding:12, borderRadius:12, boxShadow:"0 2px 6px rgba(0,0,0,0.1)"}}>
          <div style={{fontSize:18}}>Households Paid</div>
          <div style={{fontSize:28, fontWeight:700}}>{summary.households || metrics.households || "-"}</div>
        </div>
      </div>
      <pre style={{whiteSpace:"pre-wrap", marginTop:12, maxHeight:200, overflow:"auto"}}>{JSON.stringify(metrics, null, 2).slice(0, 2000)}</pre>
    </div>
  );
}
