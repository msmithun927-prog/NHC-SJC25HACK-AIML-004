"""
VOXCRYPT Automated Reporting System
Generates automated fraud reports with confidence scores and recommended actions
"""

import json
import hashlib
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import pandas as pd
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from io import BytesIO

class VOXCRYPTAutomatedReporting:
    """Automated fraud reporting system with compliance features"""
    
    def __init__(self):
        self.report_templates = {
            'fraud_analysis': self._get_fraud_analysis_template(),
            'compliance_report': self._get_compliance_template(),
            'risk_assessment': self._get_risk_assessment_template(),
            'regulatory_report': self._get_regulatory_template()
        }
        
        self.confidence_levels = {
            'VERY_HIGH': {'min': 0.9, 'color': 'green', 'action': 'Immediate Action Required'},
            'HIGH': {'min': 0.7, 'color': 'orange', 'action': 'Enhanced Review Required'},
            'MEDIUM': {'min': 0.5, 'color': 'yellow', 'action': 'Standard Review'},
            'LOW': {'min': 0.3, 'color': 'blue', 'action': 'Monitor'},
            'VERY_LOW': {'min': 0.0, 'color': 'gray', 'action': 'Routine Check'}
        }
    
    def generate_comprehensive_report(self, analysis_results: Dict[str, Any], 
                                    report_type: str = 'fraud_analysis') -> Dict[str, Any]:
        """Generate comprehensive fraud report with confidence scores and recommendations"""
        
        report_data = {
            'report_id': self._generate_report_id(),
            'timestamp': datetime.now().isoformat(),
            'report_type': report_type,
            'executive_summary': self._generate_executive_summary(analysis_results),
            'confidence_scores': self._calculate_confidence_scores(analysis_results),
            'risk_assessment': self._perform_risk_assessment(analysis_results),
            'recommended_actions': self._generate_recommended_actions(analysis_results),
            'compliance_status': self._check_compliance_status(analysis_results),
            'detailed_analysis': self._generate_detailed_analysis(analysis_results),
            'regulatory_requirements': self._check_regulatory_requirements(analysis_results),
            'evidence_summary': self._generate_evidence_summary(analysis_results)
        }
        
        return report_data
    
    def generate_pdf_report(self, report_data: Dict[str, Any]) -> bytes:
        """Generate PDF report using ReportLab"""
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Title
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            spaceAfter=30,
            alignment=1,  # Center alignment
            textColor=colors.darkblue
        )
        story.append(Paragraph("VOXCRYPT Fraud Analysis Report", title_style))
        story.append(Spacer(1, 12))
        
        # Report metadata
        metadata_data = [
            ['Report ID:', report_data['report_id']],
            ['Generated:', report_data['timestamp']],
            ['Report Type:', report_data['report_type'].replace('_', ' ').title()]
        ]
        metadata_table = Table(metadata_data, colWidths=[2*inch, 4*inch])
        metadata_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('BACKGROUND', (1, 0), (1, -1), colors.beige),
        ]))
        story.append(metadata_table)
        story.append(Spacer(1, 20))
        
        # Executive Summary
        story.append(Paragraph("Executive Summary", styles['Heading2']))
        story.append(Paragraph(report_data['executive_summary'], styles['Normal']))
        story.append(Spacer(1, 12))
        
        # Confidence Scores
        story.append(Paragraph("Confidence Scores", styles['Heading2']))
        confidence_data = [['Analysis Type', 'Confidence Score', 'Level', 'Recommended Action']]
        for analysis_type, score_data in report_data['confidence_scores'].items():
            confidence_data.append([
                analysis_type.replace('_', ' ').title(),
                f"{score_data['score']:.2f}",
                score_data['level'],
                score_data['action']
            ])
        
        confidence_table = Table(confidence_data, colWidths=[1.5*inch, 1*inch, 1*inch, 2*inch])
        confidence_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ]))
        story.append(confidence_table)
        story.append(Spacer(1, 20))
        
        # Risk Assessment
        story.append(Paragraph("Risk Assessment", styles['Heading2']))
        risk_data = report_data['risk_assessment']
        story.append(Paragraph(f"Overall Risk Level: {risk_data['overall_risk']}", styles['Normal']))
        story.append(Paragraph(f"Risk Score: {risk_data['risk_score']:.2f}", styles['Normal']))
        story.append(Paragraph(f"Risk Factors: {', '.join(risk_data['risk_factors'])}", styles['Normal']))
        story.append(Spacer(1, 12))
        
        # Recommended Actions
        story.append(Paragraph("Recommended Actions", styles['Heading2']))
        for i, action in enumerate(report_data['recommended_actions'], 1):
            story.append(Paragraph(f"{i}. {action}", styles['Normal']))
        story.append(Spacer(1, 12))
        
        # Compliance Status
        story.append(Paragraph("Compliance Status", styles['Heading2']))
        compliance_data = report_data['compliance_status']
        compliance_table_data = [
            ['Compliance Area', 'Status', 'Score'],
            ['KYC', compliance_data['kyc_status'], f"{compliance_data['kyc_score']:.1f}"],
            ['AML', compliance_data['aml_status'], f"{compliance_data['aml_score']:.1f}"],
            ['GDPR', compliance_data['gdpr_status'], f"{compliance_data['gdpr_score']:.1f}"]
        ]
        
        compliance_table = Table(compliance_table_data, colWidths=[2*inch, 1.5*inch, 1*inch])
        compliance_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkgreen),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightgreen),
        ]))
        story.append(compliance_table)
        story.append(Spacer(1, 20))
        
        # Detailed Analysis
        story.append(Paragraph("Detailed Analysis", styles['Heading2']))
        for analysis_type, details in report_data['detailed_analysis'].items():
            story.append(Paragraph(f"{analysis_type.replace('_', ' ').title()}:", styles['Heading3']))
            story.append(Paragraph(details, styles['Normal']))
            story.append(Spacer(1, 8))
        
        # Build PDF
        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()
    
    def generate_json_report(self, report_data: Dict[str, Any]) -> str:
        """Generate JSON report"""
        return json.dumps(report_data, indent=2, default=str)
    
    def generate_csv_report(self, report_data: Dict[str, Any]) -> str:
        """Generate CSV report"""
        # Create summary data for CSV
        summary_data = {
            'Report_ID': [report_data['report_id']],
            'Timestamp': [report_data['timestamp']],
            'Overall_Risk_Score': [report_data['risk_assessment']['risk_score']],
            'Overall_Risk_Level': [report_data['risk_assessment']['overall_risk']],
            'KYC_Status': [report_data['compliance_status']['kyc_status']],
            'AML_Status': [report_data['compliance_status']['aml_status']],
            'GDPR_Status': [report_data['compliance_status']['gdpr_status']]
        }
        
        # Add confidence scores
        for analysis_type, score_data in report_data['confidence_scores'].items():
            summary_data[f'{analysis_type}_confidence'] = [score_data['score']]
            summary_data[f'{analysis_type}_level'] = [score_data['level']]
        
        df = pd.DataFrame(summary_data)
        return df.to_csv(index=False)
    
    def _generate_executive_summary(self, analysis_results: Dict[str, Any]) -> str:
        """Generate executive summary"""
        fraud_prob = analysis_results.get('fraud_probability', 0)
        
        if fraud_prob > 0.8:
            return f"CRITICAL ALERT: High fraud probability detected ({fraud_prob:.1%}). Immediate investigation and action required. Multiple risk indicators present across text, audio, and image analysis."
        elif fraud_prob > 0.6:
            return f"HIGH RISK: Significant fraud indicators detected ({fraud_prob:.1%}). Enhanced review and monitoring recommended. Multiple suspicious patterns identified."
        elif fraud_prob > 0.4:
            return f"MEDIUM RISK: Some fraud indicators present ({fraud_prob:.1%}). Standard review process recommended. Monitor for additional suspicious activity."
        elif fraud_prob > 0.2:
            return f"LOW RISK: Minimal fraud indicators detected ({fraud_prob:.1%}). Routine monitoring sufficient. No immediate action required."
        else:
            return f"MINIMAL RISK: No significant fraud indicators detected ({fraud_prob:.1%}). Transaction appears legitimate. Continue standard monitoring."
    
    def _calculate_confidence_scores(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate confidence scores for each analysis type"""
        confidence_scores = {}
        
        # Text analysis confidence
        text_risk = analysis_results.get('text_risk', {})
        text_confidence = text_risk.get('risk_score', 0)
        confidence_scores['text_analysis'] = {
            'score': text_confidence,
            'level': self._get_confidence_level(text_confidence),
            'action': self._get_confidence_action(text_confidence)
        }
        
        # Audio analysis confidence
        audio_scores = analysis_results.get('audio_scores', {})
        audio_confidence = max(audio_scores.get('vocal_stress_score', 0), 
                             audio_scores.get('voice_spoofing_score', 0))
        confidence_scores['audio_analysis'] = {
            'score': audio_confidence,
            'level': self._get_confidence_level(audio_confidence),
            'action': self._get_confidence_action(audio_confidence)
        }
        
        # Image analysis confidence
        image_scores = analysis_results.get('image_scores', {})
        image_confidence = max(image_scores.get('forgery_indicator', 0), 
                             image_scores.get('deepfake_score', 0))
        confidence_scores['image_analysis'] = {
            'score': image_confidence,
            'level': self._get_confidence_level(image_confidence),
            'action': self._get_confidence_action(image_confidence)
        }
        
        # Overall fraud probability
        fraud_prob = analysis_results.get('fraud_probability', 0)
        confidence_scores['overall_fraud'] = {
            'score': fraud_prob,
            'level': self._get_confidence_level(fraud_prob),
            'action': self._get_confidence_action(fraud_prob)
        }
        
        return confidence_scores
    
    def _perform_risk_assessment(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Perform comprehensive risk assessment"""
        fraud_prob = analysis_results.get('fraud_probability', 0)
        
        risk_factors = []
        
        # Check text risk factors
        text_risk = analysis_results.get('text_risk', {})
        if text_risk.get('risk_score', 0) > 0.7:
            risk_factors.append('High text risk indicators')
        
        # Check audio risk factors
        audio_scores = analysis_results.get('audio_scores', {})
        if audio_scores.get('vocal_stress_score', 0) > 0.8:
            risk_factors.append('High vocal stress detected')
        if audio_scores.get('voice_spoofing_score', 0) > 0.7:
            risk_factors.append('Potential voice spoofing')
        
        # Check image risk factors
        image_scores = analysis_results.get('image_scores', {})
        if image_scores.get('forgery_indicator', 0) > 0.6:
            risk_factors.append('Potential image forgery')
        if image_scores.get('deepfake_score', 0) > 0.7:
            risk_factors.append('Potential deepfake detected')
        
        # Determine overall risk level
        if fraud_prob > 0.8:
            overall_risk = 'CRITICAL'
        elif fraud_prob > 0.6:
            overall_risk = 'HIGH'
        elif fraud_prob > 0.4:
            overall_risk = 'MEDIUM'
        elif fraud_prob > 0.2:
            overall_risk = 'LOW'
        else:
            overall_risk = 'MINIMAL'
        
        return {
            'overall_risk': overall_risk,
            'risk_score': fraud_prob,
            'risk_factors': risk_factors,
            'risk_trend': 'increasing' if fraud_prob > 0.5 else 'stable'
        }
    
    def _generate_recommended_actions(self, analysis_results: Dict[str, Any]) -> List[str]:
        """Generate recommended actions based on analysis"""
        actions = []
        fraud_prob = analysis_results.get('fraud_probability', 0)
        
        if fraud_prob > 0.8:
            actions.extend([
                "IMMEDIATE: Block transaction and freeze account",
                "IMMEDIATE: Notify fraud investigation team",
                "IMMEDIATE: File Suspicious Activity Report (SAR)",
                "IMMEDIATE: Contact law enforcement if necessary"
            ])
        elif fraud_prob > 0.6:
            actions.extend([
                "URGENT: Flag for manual review",
                "URGENT: Enhanced customer verification required",
                "URGENT: Monitor account for additional suspicious activity",
                "Consider filing SAR if additional evidence emerges"
            ])
        elif fraud_prob > 0.4:
            actions.extend([
                "Schedule enhanced review within 24 hours",
                "Request additional verification documents",
                "Increase monitoring frequency",
                "Review customer transaction history"
            ])
        elif fraud_prob > 0.2:
            actions.extend([
                "Continue standard monitoring",
                "Note in customer file for future reference",
                "Consider additional verification for future transactions"
            ])
        else:
            actions.extend([
                "No immediate action required",
                "Continue standard monitoring procedures",
                "Document analysis results for audit trail"
            ])
        
        return actions
    
    def _check_compliance_status(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Check compliance status for KYC, AML, GDPR"""
        return {
            'kyc_status': 'VERIFIED' if analysis_results.get('kyc_verified', False) else 'PENDING',
            'kyc_score': 85.0 if analysis_results.get('kyc_verified', False) else 45.0,
            'aml_status': 'LOW' if analysis_results.get('fraud_probability', 0) < 0.3 else 'HIGH',
            'aml_score': 90.0 if analysis_results.get('fraud_probability', 0) < 0.3 else 30.0,
            'gdpr_status': 'COMPLIANT' if analysis_results.get('gdpr_compliant', True) else 'NON_COMPLIANT',
            'gdpr_score': 95.0 if analysis_results.get('gdpr_compliant', True) else 60.0
        }
    
    def _generate_detailed_analysis(self, analysis_results: Dict[str, Any]) -> Dict[str, str]:
        """Generate detailed analysis for each component"""
        detailed_analysis = {}
        
        # Text analysis details
        text_risk = analysis_results.get('text_risk', {})
        detailed_analysis['text_analysis'] = f"""
        Text analysis revealed a risk score of {text_risk.get('risk_score', 0):.2f}. 
        Found keywords: {', '.join(text_risk.get('found_keywords', []))}. 
        Sentiment analysis shows {text_risk.get('sentiment', 'neutral')} sentiment.
        """
        
        # Audio analysis details
        audio_scores = analysis_results.get('audio_scores', {})
        detailed_analysis['audio_analysis'] = f"""
        Audio analysis detected vocal stress score of {audio_scores.get('vocal_stress_score', 0):.2f} 
        and voice spoofing score of {audio_scores.get('voice_spoofing_score', 0):.2f}. 
        Audio quality: {audio_scores.get('quality', 'unknown')}.
        """
        
        # Image analysis details
        image_scores = analysis_results.get('image_scores', {})
        detailed_analysis['image_analysis'] = f"""
        Image analysis detected forgery indicator of {image_scores.get('forgery_indicator', 0):.2f} 
        and deepfake score of {image_scores.get('deepfake_score', 0):.2f}. 
        Image appears to be {'authentic' if max(image_scores.get('forgery_indicator', 0), image_scores.get('deepfake_score', 0)) < 0.5 else 'potentially manipulated'}.
        """
        
        return detailed_analysis
    
    def _check_regulatory_requirements(self, analysis_results: Dict[str, Any]) -> Dict[str, bool]:
        """Check regulatory reporting requirements"""
        fraud_prob = analysis_results.get('fraud_probability', 0)
        amount = analysis_results.get('amount', 0)
        
        return {
            'ctr_required': amount >= 10000,  # Currency Transaction Report
            'sar_required': fraud_prob > 0.7 or amount >= 5000,  # Suspicious Activity Report
            'enhanced_due_diligence': fraud_prob > 0.5,
            'immediate_reporting': fraud_prob > 0.8
        }
    
    def _generate_evidence_summary(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate evidence summary"""
        return {
            'text_evidence': {
                'risk_score': analysis_results.get('text_risk', {}).get('risk_score', 0),
                'keywords_found': analysis_results.get('text_risk', {}).get('found_keywords', []),
                'text_length': analysis_results.get('text_risk', {}).get('text_length', 0)
            },
            'audio_evidence': {
                'stress_score': analysis_results.get('audio_scores', {}).get('vocal_stress_score', 0),
                'spoofing_score': analysis_results.get('audio_scores', {}).get('voice_spoofing_score', 0),
                'duration': analysis_results.get('audio_scores', {}).get('duration', 0)
            },
            'image_evidence': {
                'forgery_score': analysis_results.get('image_scores', {}).get('forgery_indicator', 0),
                'deepfake_score': analysis_results.get('image_scores', {}).get('deepfake_score', 0),
                'resolution': analysis_results.get('image_scores', {}).get('resolution', 'unknown')
            }
        }
    
    def _get_confidence_level(self, score: float) -> str:
        """Get confidence level based on score"""
        for level, data in self.confidence_levels.items():
            if score >= data['min']:
                return level
        return 'VERY_LOW'
    
    def _get_confidence_action(self, score: float) -> str:
        """Get recommended action based on confidence score"""
        level = self._get_confidence_level(score)
        return self.confidence_levels[level]['action']
    
    def _generate_report_id(self) -> str:
        """Generate unique report ID"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        random_hash = hashlib.md5(timestamp.encode()).hexdigest()[:8]
        return f"VOXCRYPT_{timestamp}_{random_hash}"
    
    def _get_fraud_analysis_template(self) -> Dict[str, Any]:
        """Get fraud analysis report template"""
        return {
            'sections': ['executive_summary', 'confidence_scores', 'risk_assessment', 'recommended_actions'],
            'format': 'comprehensive',
            'compliance_required': True
        }
    
    def _get_compliance_template(self) -> Dict[str, Any]:
        """Get compliance report template"""
        return {
            'sections': ['kyc_status', 'aml_status', 'gdpr_status', 'regulatory_requirements'],
            'format': 'regulatory',
            'compliance_required': True
        }
    
    def _get_risk_assessment_template(self) -> Dict[str, Any]:
        """Get risk assessment template"""
        return {
            'sections': ['risk_factors', 'risk_score', 'risk_trend', 'mitigation_strategies'],
            'format': 'risk_focused',
            'compliance_required': False
        }
    
    def _get_regulatory_template(self) -> Dict[str, Any]:
        """Get regulatory report template"""
        return {
            'sections': ['regulatory_requirements', 'reporting_obligations', 'compliance_status'],
            'format': 'regulatory',
            'compliance_required': True
        }

