import os
D = 'force-app/main/default'
OUT = 'manifest/des-sdo'
os.makedirs(OUT, exist_ok=True)
SKIP_PREFIX = ('SDO_', 'Sdo_', 'pi__', 'et4ae5__', 'maps__', 'EDY_ORGCUSTOM__', 'Maps_')

def fields(obj):
    p = f'{D}/objects/{obj}/fields'
    if not os.path.isdir(p): return []
    return [f'{obj}.{f[:-15]}' for f in sorted(os.listdir(p))
            if f.endswith('__c.field-meta.xml') and not f.startswith(SKIP_PREFIX)]

def pkg(name, types):
    x = '<?xml version="1.0" encoding="UTF-8"?>\n<Package xmlns="http://soap.sforce.com/2006/04/metadata">\n'
    for t, ms in types.items():
        x += '    <types>\n' + ''.join(f'        <members>{m}</members>\n' for m in ms) + f'        <name>{t}</name>\n    </types>\n'
    open(f'{OUT}/{name}', 'w').write(x + '    <version>67.0</version>\n</Package>\n')

STD = ['Account', 'Contact', 'Lead', 'Opportunity', 'Product2', 'Quote', 'QuoteLineItem', 'Activity']
pkg('1-skema.xml', {
    'CustomObject': ['Taman_Payment__c', 'Affiliate_Code__c', 'Commission_Statement__c', 'Redemption__c'],
    'CustomField': sum((fields(o) for o in STD), []),
    'RecordType': ['Account.Account_Taman_Safari', 'Account.Account_Pertner_TS', 'Contact.Contact_Taman_Safari',
                   'Lead.Lead_Taman_Safari', 'Opportunity.Taman_Safari', 'Event.Geolocation'],
    'BusinessProcess': ['Opportunity.Taman Safari'],
    'ValidationRule': ['Opportunity.Payment_Required_Before_Closed_Won', 'Opportunity.Payment_Terms_Locked_After_Proposal',
                       'Opportunity.Payment_Terms_Rules', 'Opportunity.Wajib_Loss_Reason_Sebelum_Closed_Lost',
                       'Opportunity.Wajib_PO_Sebelum_Closed_Won', 'Opportunity.Wajib_produk_sebelum_quotation',
                       'OpportunityLineItem.Product_Must_Match_Park_Location'],
    'CustomTab': ['Affiliate_Code__c', 'Commission_Statement__c', 'Redemption__c'],
    'Role': ['Taman_Safari_Sales_Manager', 'Taman_Safari_Sales_Rep'],
})
pkg('2-kode.xml', {
    'ApexClass': ['geoapifyController', 'OpportunityPaymentScheduler', 'OpportunityPaymentSchedulerTest',
                  'AffiliateCommissionSummaryController', 'AffiliateCommissionSummaryControllerTest',
                  'GuestRedeemVoucherController', 'GuestRedeemVoucherControllerTest',
                  'QuoteTemplatePDFController', 'QuoteTemplatePDFControllerTest',
                  'CheckInService', 'CheckInServiceTest', 'Geolocation_Controller', 'Test_Geolocation'],
    'ApexTrigger': ['OpportunityPaymentTrigger'],
    'StaticResource': ['TamanSafariLogoDark'],
    'ApexPage': ['GuestRedeemVoucher', 'QuoteTemplatePDF', 'QuoteTemplatePDFPreview'],
    'LightningComponentBundle': ['affiliateCommissionSummary', 'guestRedeemVoucher', 'geoCheckinPanel', 'geoCheckoutPanel',
                                 'geoCheckinHistory', 'salesforceCheckinMaps', 'salesforceCheckoutMaps', 'checkOutLocation',
                                 'photoCaptureModal', 'signaturePadModal'],
    'Flow': ['Redeem_Affiliate_Voucher', 'Request_New_Affiliate_Code'],
    'CustomLabel': ['GeoLocation_API_Key', 'Geolocation_URL'],
    'RemoteSiteSetting': ['Geoapify'],
})
pkg('3-app.xml', {
    'Layout': ['Account-Account Layout - Partner Taman Safari', 'Account-Account Layout - Taman Safari',
               'Contact-SDO - Contact - Taman Safari', 'Lead-Lead Layout - Taman Safari',
               'Opportunity-Opportunity Layout - Taman Safari', 'Affiliate_Code__c-Affiliate Code Layout',
               'Commission_Statement__c-Commission Statement Layout', 'Redemption__c-Redemption Layout'],
    'FlexiPage': ['Lead_Taman_Safari', 'Opportunity_Taman_Safari', 'Contact_Record_Page', 'Event_Record_Page',
                  'Taman_Safari_UtilityBar'],
    'CustomApplication': ['Taman_Safari'],
    'ContentAsset': ['images_2'],
    'Document': ['SDO_Images_Logos_Buttons', 'SDO_Images_Logos_Buttons/TamanSafariLogo', 'SDO_Images_Logos_Buttons/CompanyLogo'],
    'Letterhead': ['TamanSafari_Corporate'],
    'Workflow': ['Quote'],
    'ApprovalProcess': ['Quote.Quote_Discount_Approval'],
    'Report': ['Taman_Safari_Reports', 'Taman_Safari_Reports/Hall_of_Fame_Sales'],
    'Dashboard': ['Taman_Safari_Dashboards', 'Taman_Safari_Dashboards/Hall_of_Fame_Sales_Dashboard'],
    'PermissionSet': ['Taman_Safari_Admin_Access', 'Opportunity_Payment_Access', 'Geo_Check_In_Access',
                      'Taman_Safari_Field_Access', 'Taman_Safari_Affiliate_Portal_View',
                      'Taman_Safari_Guest_Redeem_Access', 'Forecast_Access'],
})
VISIT_CLASSES = ['ContentDocumentTriggerHandler', 'FieldSalesConfig', 'GeoUtil', 'GeoapifyService', 'GeocodeAddressQueueable',
    'StaleVisitCancelJob', 'TargetAddressGeocodeHandler', 'VisitAIPayload', 'VisitAIScoringController', 'VisitAIScoringQueueable',
    'VisitAIScoringSweepJob', 'VisitAuditController', 'VisitController', 'VisitFormTriggerHandler', 'VisitGeofenceService',
    'VisitLifecycleService', 'VisitLock', 'VisitManagerAlertQueueable', 'VisitPipelineService', 'VisitProofService',
    'VisitProofStore', 'VisitQualificationService', 'VisitRoutingService', 'VisitScoreResource', 'VisitTelemetryScorer',
    'geoapifyController']
pkg('4-visit.xml', {
    'CustomObject': ['Visit_Form__c', 'Field_Sales_Config__mdt'],
    'CustomField': ['Account.Geocoded_Address__c', 'Account.Is_Location_Locked__c', 'Account.Location_Source__c', 'Account.Visit_Pin_Location__c',
                    'Lead.Geocoded_Address__c', 'Lead.Is_Location_Locked__c', 'Lead.Location_Source__c', 'Lead.Visit_Pin_Location__c',
                    'Opportunity.Estimated_Pax__c', 'Opportunity.Event_Type__c', 'Opportunity.Interested_Packages__c',
                    'ContentVersion.Proof_Type__c', 'ContentVersion.Captured_Location__c', 'ContentVersion.Captured_At__c',
                    'ContentVersion.Image_SHA256_Hash__c'],
    'CustomMetadata': ['Field_Sales_Config.Default'],
    'CustomLabels': ['CustomLabels'],
    'CustomPermission': ['Bypass_Visit_Lock', 'Review_Visit_Investigation'],
    'CustomNotificationType': ['Field_Visit_Auto_Cancelled', 'Field_Visit_Flagged'],
    'Group': ['Field_Visit_Managers'],
    'RemoteSiteSetting': ['Geoapify_API'],
    'ApexClass': VISIT_CLASSES,
    'ApexTrigger': ['AccountTrigger', 'LeadTrigger', 'ContentDocumentTrigger', 'VisitFormTrigger'],
    'LightningComponentBundle': ['fieldVisitExperience', 'fieldVisitUtils', 'retryAiScoring', 'photoCaptureModal', 'signaturePadModal',
                                 'visitActiveInfo', 'visitAuditMap', 'visitCancelModal', 'visitCheckoutPanel', 'visitCompletionSummary',
                                 'visitContactCreateModal', 'visitGeofenceModal', 'visitQualificationForm', 'visitShortDurationModal',
                                 'visitStickyBottomBar', 'visitTargetCard', 'visitTelemetryBar'],
    'Layout': ['Visit_Form__c-Visit Form Layout'],
    'FlexiPage': ['Visit_Form_Record_Page'],
    'QuickAction': ['Visit_Form__c.Retry_AI_Scoring'],
    'CustomTab': ['Field_Visit'],
    'CustomApplication': ['Taman_Safari'],
    'ReportType': ['Field_Visits'],
    'Report': ['Field_Visit_Reports', 'Field_Visit_Reports/Visit_Verification_Summary', 'Field_Visit_Reports/Visits_by_Park_Location',
               'Field_Visit_Reports/Visits_by_Sales_Rep_and_Tier', 'Field_Visit_Reports/Weekly_Coaching'],
    'Dashboard': ['Taman_Safari_Dashboards/Field_Visit_Audit_Dashboard'],
    'PermissionSet': ['Field_Visit_Admin', 'Field_Visit_Manager', 'Field_Visit_Rep'],
})
print('manifest dibuat di', OUT)
