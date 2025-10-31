from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib import colors
from datetime import datetime
from typing import List
from app.models import ThreatAlert, TrafficStats, BlockedIP
import io

class ReportGenerator:
    def __init__(self):
        self.styles = getSampleStyleSheet()
    
    def generate_pdf_report(
        self,
        threats: List[ThreatAlert],
        stats: List[TrafficStats],
        blocked_ips: List[BlockedIP]
    ) -> io.BytesIO:
        """Generate a professional PDF security report"""
        
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        story = []
        
        # Title
        title_style = self.styles['Title']
        title = Paragraph("🔒 CyberEye Security Report", title_style)
        story.append(title)
        story.append(Spacer(1, 0.3*inch))
        
        # Report metadata
        report_date = Paragraph(
            f"<b>Report Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            self.styles['Normal']
        )
        story.append(report_date)
        story.append(Spacer(1, 0.2*inch))
        
        # Executive Summary
        summary_title = Paragraph("<b>Executive Summary</b>", self.styles['Heading1'])
        story.append(summary_title)
        story.append(Spacer(1, 0.1*inch))
        
        if stats:
            latest_stats = stats[-1]
            summary_text = f"""
            This report summarizes network security activities detected by CyberEye AI-Powered IDS.
            <br/><br/>
            <b>Total Packets Analyzed:</b> {latest_stats.total_packets}<br/>
            <b>Malicious Packets Detected:</b> {latest_stats.malicious_packets}<br/>
            <b>Current Threat Level:</b> {latest_stats.threat_level:.1f}%<br/>
            <b>Total Threats Identified:</b> {len(threats)}<br/>
            <b>IPs Blocked:</b> {len(blocked_ips)}
            """
            summary = Paragraph(summary_text, self.styles['Normal'])
            story.append(summary)
        
        story.append(Spacer(1, 0.3*inch))
        
        # Threat Analysis Table
        if threats:
            threat_title = Paragraph("<b>Detected Threats</b>", self.styles['Heading1'])
            story.append(threat_title)
            story.append(Spacer(1, 0.1*inch))
            
            threat_data = [['Time', 'Type', 'Source IP', 'Target IP', 'Confidence']]
            for threat in threats[-10:]:  # Last 10 threats
                threat_data.append([
                    threat.timestamp.strftime('%H:%M:%S'),
                    threat.threat_type.value.upper(),
                    threat.source_ip,
                    threat.target_ip,
                    f"{threat.confidence*100:.0f}%"
                ])
            
            threat_table = Table(threat_data)
            threat_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(threat_table)
        
        story.append(Spacer(1, 0.3*inch))
        
        # Blocked IPs Table
        if blocked_ips:
            blocked_title = Paragraph("<b>Blocked IP Addresses</b>", self.styles['Heading1'])
            story.append(blocked_title)
            story.append(Spacer(1, 0.1*inch))
            
            blocked_data = [['IP Address', 'Reason', 'Threat Count', 'Blocked At']]
            for blocked in blocked_ips:
                blocked_data.append([
                    blocked.ip,
                    blocked.reason,
                    str(blocked.threat_count),
                    blocked.blocked_at.strftime('%H:%M:%S')
                ])
            
            blocked_table = Table(blocked_data)
            blocked_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.red),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(blocked_table)
        
        story.append(Spacer(1, 0.3*inch))
        
        # Recommendations
        rec_title = Paragraph("<b>Security Recommendations</b>", self.styles['Heading1'])
        story.append(rec_title)
        story.append(Spacer(1, 0.1*inch))
        
        recommendations = """
        1. <b>Immediate Actions:</b> Review and investigate all blocked IP addresses<br/>
        2. <b>Firewall Rules:</b> Update firewall to permanently block repeat offenders<br/>
        3. <b>Monitoring:</b> Continue 24/7 monitoring with CyberEye IDS<br/>
        4. <b>Incident Response:</b> Document all security incidents for compliance<br/>
        5. <b>System Hardening:</b> Patch vulnerable services on high-traffic ports
        """
        rec_text = Paragraph(recommendations, self.styles['Normal'])
        story.append(rec_text)
        
        # Build PDF
        doc.build(story)
        buffer.seek(0)
        return buffer