# Lab 3: Component Modelling & Architectural Pattern Selection

**Institution:** PES University – Department of Computer Science & Engineering  
**Student Name:** Huma | **SRN:** PES2UG24AM066 | **Section:** 5A-AIML  
**Project:** Problem Statement #60 – Podcast Guest Scheduling & Outline Builder

## Deliverables

| File | Description |
| :--- | :---------- |
| `Component_Diagram_Huma_PES2UG24AM066.png` / `.pdf` | UML component diagram: 6 components, 7 interfaces (ball/socket notation), grouped into Presentation, Business and Data layers. |
| `Justification_Huma_PES2UG24AM066.docx` / `.pdf` | One-page justification: chosen architecture, two reasons, security advantage, performance benefit. |

## Architecture chosen: Layered

**Components:** Web Client UI, Scheduling Manager, Calendar Invite Service, Outline Manager, Production Notes Generator, Database.  
**Interfaces:** IBookingService, IOutlineService, IProductionSheetService, ICalendarInvite, IScheduleData, IOutlineData, IProductionData.
