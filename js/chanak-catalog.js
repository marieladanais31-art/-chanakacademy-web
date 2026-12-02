// Auto-generated from data/chanak-catalog.json — Single Source of Truth
window.CHANAK_CATALOG = {
  "entity": {
    "legalName": "Chanak TrainUp Education, Inc.",
    "brandName": "Chanak International Academy",
    "taxStatus": "501(c)(3) Nonprofit",
    "fldoeCode": "134620",
    "accreditation": "MSA-CESS Accredited K–12"
  },
  "diagnostic": {
    "priceUsd": 58,
    "priceLabel": "$58 USD"
  },
  "offCampus": {
    "viaA": {
      "id": "guided_homeschool",
      "nameEs": "Vía A — Homeschool Guiado (Solo fuera de EE. UU.)",
      "nameEn": "Pathway A — Guided Homeschool (Outside the U.S. Only)",
      "availableInUS": false,
      "spain": {
        "monthly": "70 €/mes",
        "enrollment": "180 €"
      },
      "international": {
        "monthly": "US$80/mo",
        "enrollment": "US$180"
      }
    },
    "viaB": {
      "id": "full_enrollment",
      "nameEs": "Vía B — Full Enrollment / Programa EE. UU.",
      "nameEn": "Pathway B — Full Enrollment / U.S. Program",
      "availableInUS": true,
      "availableInternational": true,
      "setupFeeUsd": 295,
      "monthsPerYear": 10,
      "tiers": [
        {
          "band": "K–5",
          "labelEs": "Elementary (Grados K–5)",
          "labelEn": "Elementary (Grades K–5)",
          "monthlyUsd": 275,
          "annualTuitionUsd": 2750,
          "annualTotalUsd": 3045,
          "quarterlyUsd": 825
        },
        {
          "band": "6–8",
          "labelEs": "Middle School (Grados 6–8)",
          "labelEn": "Middle School (Grades 6–8)",
          "monthlyUsd": 320,
          "annualTuitionUsd": 3200,
          "annualTotalUsd": 3495,
          "quarterlyUsd": 960
        },
        {
          "band": "9–12",
          "labelEs": "High School (Grados 9–12)",
          "labelEn": "High School (Grades 9–12)",
          "monthlyUsd": 365,
          "annualTuitionUsd": 3650,
          "annualTotalUsd": 3945,
          "quarterlyUsd": 1095
        }
      ]
    }
  },
  "esaStates": [
    {
      "code": "FL",
      "name": "Florida",
      "programName": "Step Up For Students / EMA (PEP)",
      "platform": "EMA",
      "billingCycle": "monthly_arrears",
      "billingLabelEn": "Monthly (as services are rendered)",
      "billingLabelEs": "Mensual (a mes vencido / servicio prestado)",
      "url": "/florida-home-education/",
      "sisProgramId": "florida-heip",
      "approvedServiceName": "Home Education Instructional Program",
      "complianceNoteEn": "Approved solely as a Home Education Instructional Program (academic support for parent-directed home education). Not a full-time private school enrollment and does not issue a school diploma or transcript.",
      "complianceNoteEs": "Aprobado únicamente como Home Education Instructional Program (apoyo académico para educación en el hogar dirigida por los padres). No es escuela privada de tiempo completo ni emite diploma o expediente escolar."
    },
    {
      "code": "AZ",
      "name": "Arizona",
      "programName": "Arizona Empowerment Scholarship Account (ESA)",
      "platform": "ClassWallet",
      "billingCycle": "quarterly_advance",
      "billingLabelEn": "Quarterly in advance (3 months + $295 initial setup)",
      "billingLabelEs": "Trimestral por adelantado (3 meses + $295 inicial)",
      "url": "/arizona/",
      "sisProgramId": "arizona-esa",
      "approvedServiceName": "K–12 Academic Support & Educational Services"
    },
    {
      "code": "AL",
      "name": "Alabama",
      "programName": "Alabama CHOOSE Act",
      "platform": "ClassWallet",
      "billingCycle": "quarterly_advance",
      "billingLabelEn": "Quarterly in advance (adjusted to $2,000/student annual cap)",
      "billingLabelEs": "Trimestral por adelantado (ajustado al tope anual de $2,000 por estudiante)",
      "url": "/alabama/",
      "sisProgramId": "alabama-homeschool",
      "approvedServiceName": "Education Service Provider (ESP) · Virtual Academic Support"
    },
    {
      "code": "SC",
      "name": "South Carolina",
      "programName": "Education Scholarship Trust Fund (ESTF)",
      "platform": "ClassWallet",
      "billingCycle": "quarterly_advance",
      "billingLabelEn": "Quarterly in advance (3 months + $295 initial setup)",
      "billingLabelEs": "Trimestral por adelantado (3 meses + $295 inicial)",
      "url": "/south-carolina/",
      "sisProgramId": "south-carolina-estf",
      "approvedServiceName": "K–12 Academic Support & Educational Services"
    },
    {
      "code": "NH",
      "name": "New Hampshire",
      "programName": "Education Freedom Accounts (EFA)",
      "platform": "ClassWallet",
      "billingCycle": "quarterly_advance",
      "billingLabelEn": "Quarterly in advance (3 months + $295 initial setup)",
      "billingLabelEs": "Trimestral por adelantado (3 meses + $295 inicial)",
      "url": "/new-hampshire/",
      "sisProgramId": "new-hampshire-efa",
      "approvedServiceName": "K–12 Academic Support & Educational Services"
    },
    {
      "code": "UT",
      "name": "Utah",
      "programName": "Utah Fits All Scholarship (UFA)",
      "platform": "Odyssey",
      "billingCycle": "monthly_arrears",
      "billingLabelEn": "Monthly (as services are rendered)",
      "billingLabelEs": "Mensual (a mes vencido / servicio prestado)",
      "url": "/utah/",
      "sisProgramId": "utah-fits-all",
      "approvedServiceName": "Monthly Virtual Academic Support Package & Initial Academic Assessment & ILP Setup"
    },
    {
      "code": "WY",
      "name": "Wyoming",
      "programName": "Wyoming Education Savings Account (ESA)",
      "platform": "Odyssey",
      "billingCycle": "monthly_arrears",
      "billingLabelEn": "Monthly (as services are rendered)",
      "billingLabelEs": "Mensual (a mes vencido / servicio prestado)",
      "url": "/wyoming/",
      "sisProgramId": "wyoming-esa",
      "approvedServiceName": "Monthly Virtual Academic Support Package & Initial Academic Assessment & ILP Setup"
    }
  ]
};
