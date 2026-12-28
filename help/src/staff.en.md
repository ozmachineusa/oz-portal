# Office Portal Guide
> For Staff and Admin: customers, invitations, visits, requests and documents

## 1. Roles
Everyone signs in at **portal.ozmachineusa.com** with an e-mail address and a password. What a person sees depends on the role.

| Role | Who | What they can do |
| Customer | The customer's contact | Sees only their own company: machines, documents, requests, signed service reports |
| Tech | Service technicians | Visits, service forms, machines (with nameplate scan), requests; opens documents |
| Staff | Office, sales, warehouse | Everything a Tech does, plus customers, invitations, access requests, document upload |
| Admin | Portal owner | Everything Staff does, plus the Users page, deleting, correcting a submitted report |

Lines marked **Admin only** in this guide are not shown to Staff.

On a computer the menu is the narrow strip of icons on the left. On a phone it is the bar at the bottom of the screen; **More** opens the pages that do not fit.

## 2. Dashboard
[img: s01_dashboard | The office Dashboard]

- **Today**: one card for each visit of the day, for all technicians: time, visit type, customer, address, phone, notes and the technician.
- **The four numbers**: visits today, days not entered in a service form, open requests and draft service reports. Press a number to open that page.
- **Next days**: the coming visits of all technicians.
- **Needs attention**: one list of what is waiting: days on site without an entry in the service form, access requests, open customer requests, Advisor requests that are not answered, drafts that are not yet signed and the records to complete.
- **Search**, at the top of every page: type a customer name or city, a serial number or model, a report number or a person's name. On a computer the **/** key or Ctrl+K opens it.

[img: s12_search | Search finds customers, machines, reports and people]
- **Access requests**: people who asked for an account on the sign-in page. The table appears at the bottom of the Dashboard when there is a request.

### Access requests
[img: s09_access | Approving an access request]

1. Press **Approve**.
2. Check name, e-mail and phone. Under **Customer company** choose the existing customer, or keep **+ New customer** to create it.
3. Press **Send invitation**. The person gets the invitation e-mail.

Press **Reject** for a request you do not know. No e-mail is sent.

## 3. Setting up a new customer
Do it in this order, so the customer finds their machines and manuals at the first sign-in:

1. **Customers**, **Add customer**: company name, address, phone.
2. On the customer page, **Add machine** for each machine: model and serial number from the nameplate, install date. In the form, **Scan the nameplate** fills in these fields from a photo; a technician can do this on site.
3. On the customer page, **Invite user**: name, e-mail and phone of the contact, then **Send invitation**.

[img: s02_customers | Customers, with the form for a new customer open]

[img: s03_invite | Inviting a customer contact from the customer page]

- The invitation link is valid for 24 hours. If it expires, the person opens the sign-in page, presses **First time here or forgot your password? Get a sign-in link by e-mail** and enters the same e-mail address the invitation went to: the portal sends the invitation again. An Admin can also press **Resend invitation** on the Users page.
- Manuals, schematics and spare-parts lists appear for the customer by model. A customer with no machine registered sees an empty page.
- **Edit customer** changes the address or phone. **Delete customer** is Admin only.

### Who has been invited
[img: s02b_portal | Customers: the Portal column shows who is invited and who has signed in]

The **Portal** column on the Customers page shows the state of each customer: **Not invited**, **Invited, not signed in** or **Signed in**. Under **Show** you can list one group only, for example the customers nobody has been invited for.

On a customer page each portal user is listed with the e-mail address and the same state. When a contact e-mail is stored in the customer's notes, **Invite user** opens with that address filled in: check it with the customer before you press **Send invitation**.

A customer user can also invite colleagues of the same company with **Invite a colleague** on their My machines page. The invitation goes out at once, without approval, and support@ gets an e-mail that names both people. The new user appears in the list on the customer page. A person who already has a portal account cannot be invited this way, and an Admin removes a user on the Users page.

### Records to complete
[img: s10_records | Records to complete: missing serial numbers and install dates]

**Records to complete**, a button on the Customers page, lists every machine without a serial number or an install date. Type the value in the table and it is saved at once; a serial number that already belongs to another machine is refused.

- The serial number matches the manuals and spare-parts lists to the machine.
- The install date starts the yearly maintenance reminder for the ALCOR, GARNET, DELTA and GEMINI series. Without it no reminder is sent.
- Under **Show**, **Customers not invited** lists the customers without a portal user and the e-mail address on file.

## 4. Planning visits
[img: s04_schedule_form | Scheduling a visit of several days without the weekend]

1. Open **Schedule** and press **Schedule visit**, or tap a day in the calendar. From a customer page, **Schedule visit** starts with that customer.
2. Choose **Customer**, **Visit type**, **Date and time** and **Duration**.
3. For more than one day choose **Days on site**. **On-site days** then lists each day: untick days without work, or press **Skip weekends**.
4. Choose the **Technician** and tick the **Machines**.
5. Write **Notes**: reason for the visit, parts to bring, contact on site.
6. Press **Save visit**.

Tap a visit in the calendar to open its card: **Service form**, **Done**, **Edit**, **Cancel visit**. In **Edit** you can also set the status back, for a visit that was cancelled or marked done by mistake. **Delete** is Admin only.

! The technician sees the visit on the Dashboard at once. If a day on site has no entry in the service form by 6:00 PM Eastern Time, the portal reminds the technician by e-mail.

## 5. Requests
[img: s08_requests | Requests from all customers]

Requests reach the portal in three ways:

| Source | Where it goes |
| A customer sends a request in the portal | **Requests**, and an e-mail to support@ |
| A technician lists spare parts requested in a service form | **Requests**, and an e-mail to sales@ and support@ when the customer signs |
| A visitor uses the public machine advisor | The **Advisor requests** tab, and an e-mail: quote requests to sales@, spare-parts requests with photos to support@ |

Press the number of parts next to a request to open it. Each part the customer chose on the drawing is shown with its part number, the quantity and the drawing with the part marked in red; **Catalog, page N** opens the PDF at that page. **Add photo of this part** keeps a photo of the real part with its part number, for the team. **Manuals & parts**, **Parts drawings by model** shows the same drawings as the customer sees.

Set the **Status** as you work: new, in progress, waiting customer, quoted, closed. The customer sees it under **My requests**. A reply to a customer's request e-mail, or to an advisor e-mail, goes straight to the person who sent it.

! The confirmation the advisor sends to a visitor says that a specialist replies, usually within one business day.

### Advisor requests
[img: s11_advisor | Advisor requests: quote lists and spare-parts requests from the public Advisor]

The **Advisor requests** tab on the Requests page shows each quote list and spare-parts request with the contact, the machines or parts and the message. **Reply by e-mail** opens your mail program with the address filled in. Press **Mark as answered** when the customer has a reply; the request then leaves the list and the Dashboard. **Show**, **All** brings the answered ones back.

## 6. Service reports
**Service reports** lists every report. A submitted report opens with **Download PDF** and **E-mail the PDF again**, which sends the report e-mail once more.

[img: s07_report_admin | A submitted report as an Admin sees it]

- A report is always in the name of a technician, a user with the Tech role. When the office starts a form, the portal takes the technician of the planned visit; without one it asks you to choose the technician first. That name is on the PDF and in the list of reports.
- A technician can change only their own drafts and reads the others; Staff and Admin can change every draft.
- **Technician (owns this draft)**, at the top of an open form, hands the draft over to another technician.
- **Void draft** on an open form cancels a form that was started by mistake.
- **Delete report** (Admin only) removes a draft or a voided report for good: press it twice. It is at the bottom of an open form and at the top of a voided report. The photos stay on the machine; signed reports cannot be deleted.
- **Edit report** reopens a signed report. After **Save correction & update PDF** the PDF is made again; the customer's signature and the date of signing stay. The **Technician** field there changes the technician of a signed report. **Admin only.**
- Before you save, answer **Send the revised report by e-mail?** **Yes, send it** e-mails the revised PDF to the contact e-mail on the report, with a copy to service@ and support@; **No, only save** sends nothing. You can still send it later with **E-mail the PDF again**.
- Report numbers run SR-26xxxx for 2026 and start again at SR-270001 in 2027.

## 7. Manuals, schematics and spare-parts lists
[img: s05_docs_upload | Upload documents and the coverage table]

1. Open **Manuals & parts**. In **Upload documents** press **Choose PDF files**, or drop several files at once.
2. The portal reads model, type and language from each file name. Check every row and correct it where needed.
3. Press **Upload all**.

| In the file name | Becomes |
| ALCOR_IV_User_Manual.pdf | ALCOR IV, User manual |
| GEMINI_V_SA_Operator_Manual.pdf | GEMINI V SA, Operator manual |
| GALAXY_II_Pneumatic.pdf | GALAXY II, Pneumatic / hydraulic schematic |
| GARNET_XS4_Electrical.pdf | GARNET XS4, Electrical diagram |
| LEO_X_Spare_Parts.pdf | LEO X, Spare-parts list |

- A file may be up to 50 MB.
- A new file replaces the current one with the same model, type, language and title. The old one stays as a previous version.
- **Coverage by model** shows what each model still misses.
- In **All documents**, the **Current** box decides which version customers see. **Delete** is Admin only.

## 8. Users (Admin only)
[img: s06_users | The Users page]

- **Invite user** invites a person in any role: Customer, Tech, Staff or Admin.
- Change a person's **Company** or **Role** directly in the table.
- A person who has not signed in yet shows "Invited …, not signed in yet". **Resend invitation** sends a fresh link, valid for 24 hours.
- Under **Guide**, press **EN** or **TR** twice to e-mail the person the portal guide for their role (PDF) in that language. New users get the English guide automatically when they set their password.
- **Remove** takes access away at once; press it twice to confirm. An account that was never used is deleted. An account whose name is on service reports, visits or requests is switched off and kept, and **Restore access** brings it back.

## 9. E-mails the portal sends
| E-mail | To | When |
| Invitation | The invited person | Invite user, or an approved access request |
| Welcome with the guide (PDF) | The new user | Once, when they accept the invitation and set their password |
| A customer invited a colleague | support@ | A customer user sends an invitation with **Invite a colleague** |
| Sign-in link | The person | They ask for a link on the sign-in page |
| Service report (PDF) | Customer contact, service@, support@ | The customer signs the service form |
| Revised service report (PDF) | Customer contact, service@, support@ | An Admin edits a signed report and chooses **Yes, send it** |
| Spare parts requested | sales@, copy to support@ | The customer signs a form that lists part requests |
| New customer request | support@ | A customer sends a request in the portal |
| Service form reminder | The technician | 6:00 PM Eastern, for a day on site without an entry |
| Advisor quote request | sales@, and a confirmation to the visitor | A visitor sends the quote list |
| Advisor spare-parts request | support@, and a confirmation to the visitor | A visitor sends the spare-parts form |

## 10. When something does not work
| What you hear | What to do |
| "I did not get the invitation." | Ask them to check the spam folder. Then they can press **Get a sign-in link by e-mail** on the sign-in page with the same address. |
| "The link does not work." | It is older than 24 hours or was already used. They ask for a new link on the sign-in page with the e-mail address the invitation went to; a different address opens the access request form instead. |
| "I see no machines." | No machine is registered for the company, or the person is linked to the wrong company. Check the customer page (Admin: the Users page). |
| "The manual is missing." | Check **Coverage by model**; upload the file for that model. |
| "The report PDF did not arrive." | Open the report and press **E-mail the PDF again**. If the contact e-mail on the report is wrong, an Admin corrects it first. |
| A report has a mistake. | An Admin uses **Edit report**. |
| The wrong technician is on a report. | Draft: change **Technician (owns this draft)** at the top of the form. Signed report: an Admin opens **Edit report**, changes **Technician** and saves. |
