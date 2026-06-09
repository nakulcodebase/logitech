# Product Requirement Document (PRD): Optivion Logistics Core Platform

## 1. Product Overview & Vision
Optivion is a high-density industrial logistics orchestrator and transport command platform. It bridges the gap between administrative warehouse operators (Transport Managers) and tactical operations personnel (Field Drivers). The platform enforces strict security validation protocols via dynamic token relays and secure computer-vision hardware checks while tracking active regional vehicles.

## 2. Target Users & Personas
* **Transport Manager (Admin User):** High-level operational supervisors who manage data compliance registries, review automated traffic logs, register transport cards, and manage truck availability.
* **Field Operator Driver (End User):** Mobile logistics handlers who authenticate identity indicators in the cabin matching government databases, access immediate route instructions, and report transit delays.

## 3. Core Feature Requirements

### FR-1: Two-Step Secure Manager Verification
* The system must validate input parameters (Username and Email) directly against an SQL datastore.
* Upon validation success, an automated 6-digit numeric token must be instantly dispatched via secure SMTP email networks.
* The system must enforce an absolute **1-minute (60-second) cutoff window** for token lifetimes.

### FR-2: Administrative Transport Card Registry
* Managers must be empowered to create immutable transport records containing the following properties:
    * Driver Name (Enforced strictly *as per Aadhaar* documents)
    * Unique Vehicle Registration Plate Number
    * Registration State Code
    * Driver Age Profile (Clamped between 18 and 70)
    * Mobile Contact Number

### FR-3: Operational Fleet Telemetry Hub
* Real-time counters tracking "Available Free Trucks", "Upcoming Orders", and "Live Trucks in Transit".
* Continuous traffic analysis ingestion log mapping spatial parameters.

### FR-4: Computer-Vision Driver Cockpit Checkpoint
* Drivers must enter text strings matching their assigned Aadhaar properties and Vehicle numbers perfectly.
* The system must request native system camera access privileges only during this interactive state.
* The camera feed captures spatial indicators to verify the driver before unlocking upcoming shipment data profiles.