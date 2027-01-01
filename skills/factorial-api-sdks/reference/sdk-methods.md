# Factorial API endpoints → SDK calls

Auto-generated from the OpenAPI spec of API version 2027-01-01, the same spec the [online reference](https://apidoc.factorialhr.com/reference) is built from. 687 endpoints across 44 namespaces.

**This is every endpoint of the public API.** To tell whether the API offers something ("does it have goals?"), look it up here: check the index below, then search this file for the term and its synonyms. If it is not here, the public API does not offer it in this version. OAuth scopes are coarse permissions, not a list of endpoints, so they cannot answer that question, and there is no need to fetch the online reference for it.

The **OAuth scope** column is the scope an OAuth token needs to call the endpoint, so an app requests the scopes of the endpoints it calls; never guess a scope from a namespace's name (`attendance` endpoints need `time_tracking`). `none` means any token can call it, and `API key only` means OAuth tokens are refused. Scopes joined by "or" are alternatives: request one of them, not both.

## Index

| namespace | resources |
| --- | --- |
| [api_public](#api_public) | credentials, webhook_subscriptions |
| [approvals](#approvals) | materialized_approvals_flows |
| [ats](#ats) | answers, application_phases, applications, candidate_sources, candidates, evaluation_forms, feedbacks, hiring_stages, job_postings, messages, questions, referrals, rejection_reasons |
| [attendance](#attendance) | break_configurations, edit_timesheet_requests, estimated_times, extra_hours_settlements, open_shifts, overtime_requests, reviews, shift_version_histories, shifts, worked_times |
| [authentication](#authentication) | email_changes |
| [banking](#banking) | bank_accounts, card_payments, transactions |
| [bookkeepers_management](#bookkeepers_management) | incidences |
| [companies](#companies) | legal_entities |
| [compensations](#compensations) | additional_compensations, concepts, cycles, employees_compensations, payroll_results, payroll_run_employees_compensations, payroll_run_participants, payroll_runs |
| [contracts](#contracts) | compensations, contract_activity_periods, contract_templates, contract_version_histories, contract_version_meta_data, contract_versions, contracts, employments, french_contract_types, german_contract_types, legal_entity_changes, materialized_templates, portuguese_contract_types, reference_contracts, spanish_contract_types, spanish_education_levels, spanish_professional_categories, spanish_working_day_types, taxonomies |
| [cost_centers](#cost_centers) | resource_distributions |
| [custom_fields](#custom_fields) | fields, options, resource_fields, values |
| [custom_resources](#custom_resources) | resources, schemas, values |
| [documents](#documents) | documents, download_urls, folders |
| [employee_secondary_managers](#employee_secondary_managers) | employee_secondary_managers |
| [employee_updates](#employee_updates) | absences, contract_changes, new_hires, personal_changes, summaries, terminations |
| [employees](#employees) | employee_groups, employees |
| [expenses](#expenses) | expensables, expenses, mileages, per_diems |
| [finance](#finance) | accounting_settings, accounts, budget_options, categories, contacts, cost_center_memberships, cost_centers, financial_document_line_items, financial_documents, journal_entries, journal_lines, ledger_account_resources, tax_codes, tax_rates, tax_types |
| [goals](#goals) | goals, target_periods |
| [holidays](#holidays) | company_holidays |
| [integrations](#integrations) | sync_run_outputs, sync_runs, syncable_states, syncable_sync_runs |
| [integrations_datev_lauds](#integrations_datev_lauds) | occupation_jobs |
| [integrations_messaging](#integrations_messaging) | business_numbers, messages |
| [it_management](#it_management) | asset_categories, it_asset_models, it_assets |
| [job_catalog](#job_catalog) | levels, node_attributes, roles, tree_nodes |
| [locations](#locations) | employees_locations, locations, work_areas |
| [marketplace](#marketplace) | installation_settings, installations |
| [payroll](#payroll) | family_situations, policy_periods, supplements |
| [payroll_employees](#payroll_employees) | german_employee_data, identifiers |
| [payroll_integrations_base](#payroll_integrations_base) | codes |
| [performance](#performance) | agreements, company_employee_score_scales, employee_score_scales, review_evaluation_answers, review_evaluation_scores, review_evaluations, review_owners, review_process_custom_templates, review_process_estimated_targets, review_process_targets, review_processes, review_questionnaire_by_strategies, review_visibility_settings, target_managers |
| [posts](#posts) | comments, groups, posts |
| [processes](#processes) | materialized_processes, processes |
| [procurement](#procurement) | po_field_values, po_line_items, po_template_field_definitions, po_template_versions, po_templates, purchase_orders, purchase_requests, types |
| [project_management](#project_management) | budget_strategies, expense_records, exportable_expenses, imputable_projects, planned_records, project_roles, project_task_comments, project_tasks, project_workers, projects, rates, subproject_workers, subprojects, time_records |
| [shift_management](#shift_management) | shifts |
| [tasks](#tasks) | task_files, tasks |
| [teams](#teams) | memberships, teams |
| [time_planning](#time_planning) | planned_breaks, planning_versions |
| [time_settings](#time_settings) | break_configurations, split_custom_time_range_categories |
| [timeoff](#timeoff) | allowance_incidences, allowance_stats, allowances, blocked_periods, french_leave_day_counts, leave_change_requests, leave_types, leaves, policies, policy_assignments, policy_timelines |
| [trainings](#trainings) | categories, session_access_memberships, session_attendances, sessions, training_class_memberships, training_classes, training_memberships, trainings |
| [work_schedule](#work_schedule) | day_configurations, overlap_periods, schedules |

The SDK call column shows the **TypeScript** accessor and request shape (`client.<namespace>.<resource>.<method>({ path, query, body })`). The Python SDK uses the same namespaces/resources in `snake_case` (and `collect_all()` instead of `all()` on a resource that has an API action named `all`), but takes the path id positionally: `get(id)`, `update(id, body=...)`. The Ruby column shows the full call on an `F::Api.new` client, with its required params as named keywords; optional query params go in a trailing `query_params:` hash and bodies under their `*_request` keyword (every listable resource also has `paginate` and `all`). `body` contents are endpoint-specific; see the [online reference](https://apidoc.factorialhr.com/reference) for exact fields.

## api_public

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.apiPublic.credentials.list()` | `api.api_public.credential.list` | GET | `/api/2027-01-01/resources/api_public/credentials` | none | Reads all Credentials |
| `client.apiPublic.webhookSubscriptions.list()` | `api.api_public.webhook_subscription.list` | GET | `/api/2027-01-01/resources/api_public/webhook_subscriptions` | none | Reads all Webhook subscriptions |
| `client.apiPublic.webhookSubscriptions.create({ body })` | `api.api_public.webhook_subscription.create` | POST | `/api/2027-01-01/resources/api_public/webhook_subscriptions` | none | Creates a Webhook subscription |
| `client.apiPublic.webhookSubscriptions.delete({ path: { id } })` | `api.api_public.webhook_subscription.delete(id:)` | DELETE | `/api/2027-01-01/resources/api_public/webhook_subscriptions/{id}` | none | Deletes a Webhook subscription |
| `client.apiPublic.webhookSubscriptions.get({ path: { id } })` | `api.api_public.webhook_subscription.get(id:)` | GET | `/api/2027-01-01/resources/api_public/webhook_subscriptions/{id}` | none | Reads a single Webhook subscription |
| `client.apiPublic.webhookSubscriptions.update({ path: { id }, body })` | `api.api_public.webhook_subscription.update(id:)` | PUT | `/api/2027-01-01/resources/api_public/webhook_subscriptions/{id}` | none | Updates a Webhook subscription |

## approvals

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.approvals.materializedApprovalsFlows.approveResource` | `api.approvals.materialized_approvals_flow.approve_resource` | POST | `/api/2027-01-01/resources/approvals/materialized_approvals_flows/approve_resource` | `approvals` | Approves an approval flow by resource |
| `client.approvals.materializedApprovalsFlows.rejectResource` | `api.approvals.materialized_approvals_flow.reject_resource` | POST | `/api/2027-01-01/resources/approvals/materialized_approvals_flows/reject_resource` | `approvals` | Rejects an approval flow by resource |

## ats

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.ats.answers.list()` | `api.ats.answer.list` | GET | `/api/2027-01-01/resources/ats/answers` | `recruitment` | Reads all Answers |
| `client.ats.answers.create({ body })` | `api.ats.answer.create` | POST | `/api/2027-01-01/resources/ats/answers` | `recruitment` | Creates an Answer |
| `client.ats.answers.get({ path: { id } })` | `api.ats.answer.get(id:)` | GET | `/api/2027-01-01/resources/ats/answers/{id}` | `recruitment` | Reads a single Answer |
| `client.ats.applicationPhases.list()` | `api.ats.application_phase.list` | GET | `/api/2027-01-01/resources/ats/application_phases` | `recruitment` | Reads all Application phases |
| `client.ats.applicationPhases.get({ path: { id } })` | `api.ats.application_phase.get(id:)` | GET | `/api/2027-01-01/resources/ats/application_phases/{id}` | `recruitment` | Reads a single Application phase |
| `client.ats.applications.list()` | `api.ats.application.list` | GET | `/api/2027-01-01/resources/ats/applications` | `recruitment` | Reads all Applications |
| `client.ats.applications.create({ body })` | `api.ats.application.create` | POST | `/api/2027-01-01/resources/ats/applications` | `recruitment` | Creates an Application |
| `client.ats.applications.apply` | `api.ats.application.apply` | POST | `/api/2027-01-01/resources/ats/applications/apply` | `recruitment` | Applies an Application |
| `client.ats.applications.moveToPhase` | `api.ats.application.move_to_phase` | POST | `/api/2027-01-01/resources/ats/applications/move_to_phase` | `recruitment` | Move to phases an Application |
| `client.ats.applications.delete({ path: { id } })` | `api.ats.application.delete(id:)` | DELETE | `/api/2027-01-01/resources/ats/applications/{id}` | `recruitment` | Deletes an Application |
| `client.ats.applications.get({ path: { id } })` | `api.ats.application.get(id:)` | GET | `/api/2027-01-01/resources/ats/applications/{id}` | `recruitment` | Reads a single Application |
| `client.ats.applications.update({ path: { id }, body })` | `api.ats.application.update(id:)` | PUT | `/api/2027-01-01/resources/ats/applications/{id}` | `recruitment` | Updates an Application |
| `client.ats.candidateSources.list()` | `api.ats.candidate_source.list` | GET | `/api/2027-01-01/resources/ats/candidate_sources` | `recruitment` | Reads all Candidate sources |
| `client.ats.candidateSources.get({ path: { id } })` | `api.ats.candidate_source.get(id:)` | GET | `/api/2027-01-01/resources/ats/candidate_sources/{id}` | `recruitment` | Reads a single Candidate source |
| `client.ats.candidates.list()` | `api.ats.candidate.list` | GET | `/api/2027-01-01/resources/ats/candidates` | `recruitment` | Reads all Candidates |
| `client.ats.candidates.create({ body })` | `api.ats.candidate.create` | POST | `/api/2027-01-01/resources/ats/candidates` | `recruitment` | Creates a Candidate |
| `client.ats.candidates.delete({ path: { id } })` | `api.ats.candidate.delete(id:)` | DELETE | `/api/2027-01-01/resources/ats/candidates/{id}` | `recruitment` | Deletes a Candidate |
| `client.ats.candidates.get({ path: { id } })` | `api.ats.candidate.get(id:)` | GET | `/api/2027-01-01/resources/ats/candidates/{id}` | `recruitment` | Reads a single Candidate |
| `client.ats.candidates.update({ path: { id }, body })` | `api.ats.candidate.update(id:)` | PUT | `/api/2027-01-01/resources/ats/candidates/{id}` | `recruitment` | Updates a Candidate |
| `client.ats.evaluationForms.list()` | `api.ats.evaluation_form.list` | GET | `/api/2027-01-01/resources/ats/evaluation_forms` | `recruitment` | Reads all Evaluation forms |
| `client.ats.evaluationForms.saveAsTemplate` | `api.ats.evaluation_form.save_as_template` | POST | `/api/2027-01-01/resources/ats/evaluation_forms/save_as_template` | `recruitment` | Save as templates an Evaluation form |
| `client.ats.evaluationForms.get({ path: { id } })` | `api.ats.evaluation_form.get(id:)` | GET | `/api/2027-01-01/resources/ats/evaluation_forms/{id}` | `recruitment` | Reads a single Evaluation form |
| `client.ats.feedbacks.list()` | `api.ats.feedback.list` | GET | `/api/2027-01-01/resources/ats/feedbacks` | `recruitment` | Reads all Feedbacks |
| `client.ats.feedbacks.create({ body })` | `api.ats.feedback.create` | POST | `/api/2027-01-01/resources/ats/feedbacks` | `recruitment` | Creates a Feedback |
| `client.ats.feedbacks.delete({ path: { id } })` | `api.ats.feedback.delete(id:)` | DELETE | `/api/2027-01-01/resources/ats/feedbacks/{id}` | `recruitment` | Deletes a Feedback |
| `client.ats.feedbacks.get({ path: { id } })` | `api.ats.feedback.get(id:)` | GET | `/api/2027-01-01/resources/ats/feedbacks/{id}` | `recruitment` | Reads a single Feedback |
| `client.ats.feedbacks.update({ path: { id }, body })` | `api.ats.feedback.update(id:)` | PUT | `/api/2027-01-01/resources/ats/feedbacks/{id}` | `recruitment` | Updates a Feedback |
| `client.ats.hiringStages.list()` | `api.ats.hiring_stage.list` | GET | `/api/2027-01-01/resources/ats/hiring_stages` | `recruitment` | Reads all Hiring stages |
| `client.ats.hiringStages.get({ path: { id } })` | `api.ats.hiring_stage.get(id:)` | GET | `/api/2027-01-01/resources/ats/hiring_stages/{id}` | `recruitment` | Reads a single Hiring stage |
| `client.ats.jobPostings.list()` | `api.ats.job_posting.list` | GET | `/api/2027-01-01/resources/ats/job_postings` | `recruitment` | Reads all Job postings |
| `client.ats.jobPostings.create({ body })` | `api.ats.job_posting.create` | POST | `/api/2027-01-01/resources/ats/job_postings` | `recruitment` | Creates a Job posting |
| `client.ats.jobPostings.duplicate` | `api.ats.job_posting.duplicate` | POST | `/api/2027-01-01/resources/ats/job_postings/duplicate` | `recruitment` | Duplicates a Job posting |
| `client.ats.jobPostings.delete({ path: { id } })` | `api.ats.job_posting.delete(id:)` | DELETE | `/api/2027-01-01/resources/ats/job_postings/{id}` | `recruitment` | Deletes a Job posting |
| `client.ats.jobPostings.get({ path: { id } })` | `api.ats.job_posting.get(id:)` | GET | `/api/2027-01-01/resources/ats/job_postings/{id}` | `recruitment` | Reads a single Job posting |
| `client.ats.jobPostings.update({ path: { id }, body })` | `api.ats.job_posting.update(id:)` | PUT | `/api/2027-01-01/resources/ats/job_postings/{id}` | `recruitment` | Updates a Job posting |
| `client.ats.messages.list()` | `api.ats.message.list(last_per_conversation:)` | GET | `/api/2027-01-01/resources/ats/messages` | `recruitment` | Reads all Messages |
| `client.ats.messages.create({ body })` | `api.ats.message.create(content:, sent_by_id:, sent_by_type:, ats_application_id:, attachments:, topic:, send_as_corporate_email:)` | POST | `/api/2027-01-01/resources/ats/messages` | `recruitment` | Creates a Message |
| `client.ats.messages.get({ path: { id } })` | `api.ats.message.get(id:)` | GET | `/api/2027-01-01/resources/ats/messages/{id}` | `recruitment` | Reads a single Message |
| `client.ats.questions.list()` | `api.ats.question.list` | GET | `/api/2027-01-01/resources/ats/questions` | `recruitment` | Reads all Questions |
| `client.ats.questions.create({ body })` | `api.ats.question.create` | POST | `/api/2027-01-01/resources/ats/questions` | `recruitment` | Creates a Question |
| `client.ats.questions.delete({ path: { id } })` | `api.ats.question.delete(id:)` | DELETE | `/api/2027-01-01/resources/ats/questions/{id}` | `recruitment` | Deletes a Question |
| `client.ats.questions.get({ path: { id } })` | `api.ats.question.get(id:)` | GET | `/api/2027-01-01/resources/ats/questions/{id}` | `recruitment` | Reads a single Question |
| `client.ats.questions.update({ path: { id }, body })` | `api.ats.question.update(id:)` | PUT | `/api/2027-01-01/resources/ats/questions/{id}` | `recruitment` | Updates a Question |
| `client.ats.referrals.list()` | — | GET | `/api/2027-01-01/resources/ats/referrals` | `recruitment` | Reads all Referrals |
| `client.ats.referrals.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/ats/referrals/{id}` | `recruitment` | Reads a single Referral |
| `client.ats.rejectionReasons.list()` | `api.ats.rejection_reason.list` | GET | `/api/2027-01-01/resources/ats/rejection_reasons` | `recruitment` | Reads all Rejection reasons |
| `client.ats.rejectionReasons.get({ path: { id } })` | `api.ats.rejection_reason.get(id:)` | GET | `/api/2027-01-01/resources/ats/rejection_reasons/{id}` | `recruitment` | Reads a single Rejection reason |

## attendance

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.attendance.breakConfigurations.list()` | `api.attendance.break_configuration.list` | GET | `/api/2027-01-01/resources/attendance/break_configurations` | `time_tracking` | Reads all Break configurations |
| `client.attendance.breakConfigurations.create({ body })` | `api.attendance.break_configuration.create` | POST | `/api/2027-01-01/resources/attendance/break_configurations` | `time_tracking` | Creates a Break configuration |
| `client.attendance.breakConfigurations.get({ path: { id } })` | `api.attendance.break_configuration.get(id:)` | GET | `/api/2027-01-01/resources/attendance/break_configurations/{id}` | `time_tracking` | Reads a single Break configuration |
| `client.attendance.breakConfigurations.update({ path: { id }, body })` | `api.attendance.break_configuration.update(id:)` | PUT | `/api/2027-01-01/resources/attendance/break_configurations/{id}` | `time_tracking` | Updates a Break configuration |
| `client.attendance.editTimesheetRequests.list()` | `api.attendance.edit_timesheet_request.list` | GET | `/api/2027-01-01/resources/attendance/edit_timesheet_requests` | `time_tracking` | Reads all Edit timesheet requests |
| `client.attendance.editTimesheetRequests.create({ body })` | `api.attendance.edit_timesheet_request.create` | POST | `/api/2027-01-01/resources/attendance/edit_timesheet_requests` | `time_tracking` | Creates an Edit timesheet request |
| `client.attendance.editTimesheetRequests.delete({ path: { id } })` | `api.attendance.edit_timesheet_request.delete(id:)` | DELETE | `/api/2027-01-01/resources/attendance/edit_timesheet_requests/{id}` | `time_tracking` | Deletes an Edit timesheet request |
| `client.attendance.editTimesheetRequests.get({ path: { id } })` | `api.attendance.edit_timesheet_request.get(id:)` | GET | `/api/2027-01-01/resources/attendance/edit_timesheet_requests/{id}` | `time_tracking` | Reads all Edit timesheet requests |
| `client.attendance.editTimesheetRequests.update({ path: { id }, body })` | `api.attendance.edit_timesheet_request.update(id:)` | PUT | `/api/2027-01-01/resources/attendance/edit_timesheet_requests/{id}` | `time_tracking` | Updates an Edit timesheet request |
| `client.attendance.estimatedTimes.list()` | `api.attendance.estimated_time.list(start_on:, end_on:, employee_ids:)` | GET | `/api/2027-01-01/resources/attendance/estimated_times` | `time_tracking` | Reads all Estimated times |
| `client.attendance.extraHoursSettlements.list()` | — | GET | `/api/2027-01-01/resources/attendance/extra_hours_settlements` | `time_tracking` | Reads the extra hours each rule settled |
| `client.attendance.openShifts.list()` | `api.attendance.open_shift.list` | GET | `/api/2027-01-01/resources/attendance/open_shifts` | `time_tracking` | Reads all Open shifts |
| `client.attendance.overtimeRequests.list()` | `api.attendance.overtime_request.list(include_approval_flow:)` | GET | `/api/2027-01-01/resources/attendance/overtime_requests` | `time_tracking` | Reads all Overtime requests |
| `client.attendance.overtimeRequests.create({ body })` | `api.attendance.overtime_request.create` | POST | `/api/2027-01-01/resources/attendance/overtime_requests` | `time_tracking` | Creates an Overtime request |
| `client.attendance.overtimeRequests.approve` | `api.attendance.overtime_request.approve` | POST | `/api/2027-01-01/resources/attendance/overtime_requests/approve` | `time_tracking` | Approves an Overtime request |
| `client.attendance.overtimeRequests.reject` | `api.attendance.overtime_request.reject` | POST | `/api/2027-01-01/resources/attendance/overtime_requests/reject` | `time_tracking` | Rejects an Overtime request |
| `client.attendance.overtimeRequests.delete({ path: { id } })` | `api.attendance.overtime_request.delete(id:)` | DELETE | `/api/2027-01-01/resources/attendance/overtime_requests/{id}` | `time_tracking` | Deletes an Overtime request |
| `client.attendance.overtimeRequests.get({ path: { id } })` | `api.attendance.overtime_request.get(id:)` | GET | `/api/2027-01-01/resources/attendance/overtime_requests/{id}` | `time_tracking` | Reads a single Overtime request |
| `client.attendance.overtimeRequests.update({ path: { id }, body })` | `api.attendance.overtime_request.update(id:)` | PUT | `/api/2027-01-01/resources/attendance/overtime_requests/{id}` | `time_tracking` | Updates an Overtime request |
| `client.attendance.reviews.list()` | `api.attendance.review.list(employee_ids:, start_on:, end_on:, reviewed_at:)` | GET | `/api/2027-01-01/resources/attendance/reviews` | `time_tracking` | Reads all Reviews |
| `client.attendance.reviews.bulkCreate` | `api.attendance.review.bulk_create` | POST | `/api/2027-01-01/resources/attendance/reviews/bulk_create` | `time_tracking` | Bulk creates a Review |
| `client.attendance.reviews.bulkDestroy` | `api.attendance.review.bulk_destroy` | POST | `/api/2027-01-01/resources/attendance/reviews/bulk_destroy` | `time_tracking` | Bulk destroys a Review |
| `client.attendance.shiftVersionHistories.list()` | — | GET | `/api/2027-01-01/resources/attendance/shift_version_histories` | `time_tracking` | Reads the version history of shifts |
| `client.attendance.shifts.list()` | `api.attendance.shift.list(half_day:, sort_created_at_asc:)` | GET | `/api/2027-01-01/resources/attendance/shifts` | `time_tracking` | Reads all Shifts |
| `client.attendance.shifts.create({ body })` | `api.attendance.shift.create` | POST | `/api/2027-01-01/resources/attendance/shifts` | `time_tracking` | Creates a shift |
| `client.attendance.shifts.autofill` | `api.attendance.shift.autofill` | POST | `/api/2027-01-01/resources/attendance/shifts/autofill` | `time_tracking` | Autofills a Shift |
| `client.attendance.shifts.breakEnd` | `api.attendance.shift.break_end` | POST | `/api/2027-01-01/resources/attendance/shifts/break_end` | `time_tracking` | Break ends a Shift |
| `client.attendance.shifts.breakStart` | `api.attendance.shift.break_start` | POST | `/api/2027-01-01/resources/attendance/shifts/break_start` | `time_tracking` | Break starts a Shift |
| `client.attendance.shifts.clockIn` | `api.attendance.shift.clock_in` | POST | `/api/2027-01-01/resources/attendance/shifts/clock_in` | `time_tracking` | Clocks in a shift |
| `client.attendance.shifts.clockOut` | `api.attendance.shift.clock_out` | POST | `/api/2027-01-01/resources/attendance/shifts/clock_out` | `time_tracking` | Clocks out a shift |
| `client.attendance.shifts.toggleClock` | `api.attendance.shift.toggle_clock` | POST | `/api/2027-01-01/resources/attendance/shifts/toggle_clock` | `time_tracking` | Clock in/out a shift |
| `client.attendance.shifts.delete({ path: { id } })` | `api.attendance.shift.delete(id:)` | DELETE | `/api/2027-01-01/resources/attendance/shifts/{id}` | `time_tracking` | Deletes a Shift |
| `client.attendance.shifts.get({ path: { id } })` | `api.attendance.shift.get(id:)` | GET | `/api/2027-01-01/resources/attendance/shifts/{id}` | `time_tracking` | Reads a single Shift |
| `client.attendance.shifts.update({ path: { id }, body })` | `api.attendance.shift.update(id:)` | PUT | `/api/2027-01-01/resources/attendance/shifts/{id}` | `time_tracking` | Updates a Shift |
| `client.attendance.workedTimes.list()` | `api.attendance.worked_time.list(include_time_range_category:, include_non_attendable_employees:)` | GET | `/api/2027-01-01/resources/attendance/worked_times` | `time_tracking` | Reads all Worked times |
| `client.attendance.workedTimes.get({ path: { id } })` | `api.attendance.worked_time.get(id:)` | GET | `/api/2027-01-01/resources/attendance/worked_times/{id}` | `time_tracking` | Reads a single Worked time |

## authentication

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.authentication.emailChanges.create({ body })` | — | POST | `/api/2027-01-01/resources/authentication/email_changes` | `employees` | Request a change of an employee's login email. |
| `client.authentication.emailChanges.cancel` | — | POST | `/api/2027-01-01/resources/authentication/email_changes/cancel` | `employees` | Cancel a pending login email change. |

## banking

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.banking.bankAccounts.list()` | `api.banking.bank_account.list` | GET | `/api/2027-01-01/resources/banking/bank_accounts` | `banking` | Reads all Bank accounts |
| `client.banking.bankAccounts.createManual` | `api.banking.bank_account.create_manual` | POST | `/api/2027-01-01/resources/banking/bank_accounts/create_manual` | `banking` | Create manuals a Bank account |
| `client.banking.bankAccounts.get({ path: { id } })` | `api.banking.bank_account.get(id:)` | GET | `/api/2027-01-01/resources/banking/bank_accounts/{id}` | `banking` | Reads a single Bank account |
| `client.banking.cardPayments.list()` | `api.banking.card_payment.list` | GET | `/api/2027-01-01/resources/banking/card_payments` | API key only | Reads all Card payments |
| `client.banking.cardPayments.get({ path: { id } })` | `api.banking.card_payment.get(id:)` | GET | `/api/2027-01-01/resources/banking/card_payments/{id}` | API key only | Reads a single Card payment |
| `client.banking.transactions.list()` | `api.banking.transaction.list` | GET | `/api/2027-01-01/resources/banking/transactions` | `banking` | Reads all Transactions |
| `client.banking.transactions.get({ path: { id } })` | `api.banking.transaction.get(id:)` | GET | `/api/2027-01-01/resources/banking/transactions/{id}` | `banking` | Reads a single Transaction |

## bookkeepers_management

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.bookkeepersManagement.incidences.list()` | `api.bookkeepers_management.incidence.list` | GET | `/api/2027-01-01/resources/bookkeepers_management/incidences` | `employee_updates` | Reads all Incidences |
| `client.bookkeepersManagement.incidences.get({ path: { id } })` | `api.bookkeepers_management.incidence.get(id:)` | GET | `/api/2027-01-01/resources/bookkeepers_management/incidences/{id}` | `employee_updates` | Reads a single Incidence |
| `client.bookkeepersManagement.incidences.update({ path: { id }, body })` | `api.bookkeepers_management.incidence.update(id:)` | PUT | `/api/2027-01-01/resources/bookkeepers_management/incidences/{id}` | `employee_updates` | Updates an Incidence |

## companies

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.companies.legalEntities.list()` | `api.companies.legal_entity.list` | GET | `/api/2027-01-01/resources/companies/legal_entities` | `company_legal_entities` | Reads all Legal entities |
| `client.companies.legalEntities.create({ body })` | `api.companies.legal_entity.create` | POST | `/api/2027-01-01/resources/companies/legal_entities` | API key only | Creates a Legal entity |
| `client.companies.legalEntities.get({ path: { id } })` | `api.companies.legal_entity.get(id:)` | GET | `/api/2027-01-01/resources/companies/legal_entities/{id}` | `company_legal_entities` | Reads a single Legal entity |

## compensations

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.compensations.additionalCompensations.list()` | `api.compensations.additional_compensation.list` | GET | `/api/2027-01-01/resources/compensations/additional_compensations` | `compensations` | Reads all Additional compensations |
| `client.compensations.additionalCompensations.create({ body })` | `api.compensations.additional_compensation.create` | POST | `/api/2027-01-01/resources/compensations/additional_compensations` | `compensations` | Creates an Additional compensation |
| `client.compensations.additionalCompensations.delete({ path: { id } })` | `api.compensations.additional_compensation.delete(id:)` | DELETE | `/api/2027-01-01/resources/compensations/additional_compensations/{id}` | `compensations` | Deletes an Additional compensation |
| `client.compensations.additionalCompensations.get({ path: { id } })` | `api.compensations.additional_compensation.get(id:)` | GET | `/api/2027-01-01/resources/compensations/additional_compensations/{id}` | `compensations` | Reads a single Additional compensation |
| `client.compensations.additionalCompensations.update({ path: { id }, body })` | `api.compensations.additional_compensation.update(id:)` | PUT | `/api/2027-01-01/resources/compensations/additional_compensations/{id}` | `compensations` | Updates an Additional compensation |
| `client.compensations.concepts.list()` | `api.compensations.concept.list` | GET | `/api/2027-01-01/resources/compensations/concepts` | `payroll` | Reads all Concepts |
| `client.compensations.concepts.create({ body })` | `api.compensations.concept.create` | POST | `/api/2027-01-01/resources/compensations/concepts` | `payroll` | Creates a Concept |
| `client.compensations.concepts.get({ path: { id } })` | `api.compensations.concept.get(id:)` | GET | `/api/2027-01-01/resources/compensations/concepts/{id}` | `payroll` | Reads a single Concept |
| `client.compensations.concepts.update({ path: { id }, body })` | `api.compensations.concept.update(id:)` | PUT | `/api/2027-01-01/resources/compensations/concepts/{id}` | `payroll` | Updates a Concept |
| `client.compensations.cycles.list()` | `api.compensations.cycle.list` | GET | `/api/2027-01-01/resources/compensations/cycles` | `compensations` | Reads all Cycles |
| `client.compensations.cycles.get({ path: { id } })` | `api.compensations.cycle.get(id:)` | GET | `/api/2027-01-01/resources/compensations/cycles/{id}` | `compensations` | Reads a single Cycle |
| `client.compensations.employeesCompensations.list()` | `api.compensations.employees_compensation.list` | GET | `/api/2027-01-01/resources/compensations/employees_compensations` | `compensations` | Reads all Employees compensations |
| `client.compensations.employeesCompensations.create({ body })` | `api.compensations.employees_compensation.create` | POST | `/api/2027-01-01/resources/compensations/employees_compensations` | `compensations` | Creates an Employees compensation |
| `client.compensations.employeesCompensations.delete({ path: { id } })` | `api.compensations.employees_compensation.delete(id:)` | DELETE | `/api/2027-01-01/resources/compensations/employees_compensations/{id}` | `compensations` | Deletes an Employees compensation |
| `client.compensations.employeesCompensations.get({ path: { id } })` | `api.compensations.employees_compensation.get(id:)` | GET | `/api/2027-01-01/resources/compensations/employees_compensations/{id}` | `compensations` | Reads a single Employees compensation |
| `client.compensations.employeesCompensations.update({ path: { id }, body })` | `api.compensations.employees_compensation.update(id:)` | PUT | `/api/2027-01-01/resources/compensations/employees_compensations/{id}` | `compensations` | Updates an Employees compensation |
| `client.compensations.payrollResults.list()` | `api.compensations.payroll_result.list` | GET | `/api/2027-01-01/resources/compensations/payroll_results` | `compensations` | Reads all Payroll results |
| `client.compensations.payrollResults.bulkCreate` | `api.compensations.payroll_result.bulk_create` | POST | `/api/2027-01-01/resources/compensations/payroll_results/bulk_create` | `compensations` | Bulk creates a Payroll result |
| `client.compensations.payrollResults.get({ path: { id } })` | `api.compensations.payroll_result.get(id:)` | GET | `/api/2027-01-01/resources/compensations/payroll_results/{id}` | `compensations` | Reads a single Payroll result |
| `client.compensations.payrollRunEmployeesCompensations.list()` | `api.compensations.payroll_run_employees_compensation.list` | GET | `/api/2027-01-01/resources/compensations/payroll_run_employees_compensations` | `compensations` | Reads all Payroll run employees compensations |
| `client.compensations.payrollRunEmployeesCompensations.get({ path: { id } })` | `api.compensations.payroll_run_employees_compensation.get(id:)` | GET | `/api/2027-01-01/resources/compensations/payroll_run_employees_compensations/{id}` | `compensations` | Reads a single Payroll run employees compensation |
| `client.compensations.payrollRunParticipants.list()` | — | GET | `/api/2027-01-01/resources/compensations/payroll_run_participants` | `compensations` | Reads all Payroll run participants |
| `client.compensations.payrollRuns.list()` | `api.compensations.payroll_run.list` | GET | `/api/2027-01-01/resources/compensations/payroll_runs` | `compensations` | Reads all Payroll runs |
| `client.compensations.payrollRuns.get({ path: { id } })` | `api.compensations.payroll_run.get(id:)` | GET | `/api/2027-01-01/resources/compensations/payroll_runs/{id}` | `compensations` | Reads a single Payroll run |

## contracts

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.contracts.compensations.list()` | `api.contracts.compensation.list` | GET | `/api/2027-01-01/resources/contracts/compensations` | `contracts` | Reads all Compensations |
| `client.contracts.compensations.create({ body })` | `api.contracts.compensation.create` | POST | `/api/2027-01-01/resources/contracts/compensations` | `contracts` | Creates a Compensation |
| `client.contracts.compensations.delete({ path: { id } })` | `api.contracts.compensation.delete(id:)` | DELETE | `/api/2027-01-01/resources/contracts/compensations/{id}` | `contracts` | Deletes a Compensation |
| `client.contracts.compensations.get({ path: { id } })` | `api.contracts.compensation.get(id:)` | GET | `/api/2027-01-01/resources/contracts/compensations/{id}` | `contracts` | Reads a single Compensation |
| `client.contracts.compensations.update({ path: { id }, body })` | `api.contracts.compensation.update(id:)` | PUT | `/api/2027-01-01/resources/contracts/compensations/{id}` | `contracts` | Updates a Compensation |
| `client.contracts.contractActivityPeriods.list()` | `api.contracts.contract_activity_period.list(contract_id:)` | GET | `/api/2027-01-01/resources/contracts/contract_activity_periods` | `contracts` | List the activity periods of a contract. |
| `client.contracts.contractTemplates.list()` | `api.contracts.contract_template.list` | GET | `/api/2027-01-01/resources/contracts/contract_templates` | `contracts` | Reads all Contract templates |
| `client.contracts.contractTemplates.get({ path: { id } })` | `api.contracts.contract_template.get(id:)` | GET | `/api/2027-01-01/resources/contracts/contract_templates/{id}` | `contracts` | Reads a single Contract template |
| `client.contracts.contractVersionHistories.list()` | `api.contracts.contract_version_history.list` | GET | `/api/2027-01-01/resources/contracts/contract_version_histories` | `contracts` | Reads all Contract version histories |
| `client.contracts.contractVersionHistories.get({ path: { id } })` | `api.contracts.contract_version_history.get(id:)` | GET | `/api/2027-01-01/resources/contracts/contract_version_histories/{id}` | `contracts` | Reads a single Contract version history |
| `client.contracts.contractVersionMetaData.list()` | `api.contracts.contract_version_meta_datum.list(contract_version_ids:)` | GET | `/api/2027-01-01/resources/contracts/contract_version_meta_data` | `contracts` | Reads all Contract version meta data |
| `client.contracts.contractVersions.list()` | `api.contracts.contract_version.list(job_catalog_tree_node_uuids:)` | GET | `/api/2027-01-01/resources/contracts/contract_versions` | `contracts` | Reads all Contract versions |
| `client.contracts.contractVersions.create({ body })` | `api.contracts.contract_version.create` | POST | `/api/2027-01-01/resources/contracts/contract_versions` | `contracts` | Creates a Contract version |
| `client.contracts.contractVersions.delete({ path: { id } })` | `api.contracts.contract_version.delete(id:)` | DELETE | `/api/2027-01-01/resources/contracts/contract_versions/{id}` | `contracts` | Deletes a Contract version |
| `client.contracts.contractVersions.get({ path: { id } })` | `api.contracts.contract_version.get(id:)` | GET | `/api/2027-01-01/resources/contracts/contract_versions/{id}` | `contracts` | Reads a single Contract version |
| `client.contracts.contractVersions.update({ path: { id }, body })` | `api.contracts.contract_version.update(id:)` | PUT | `/api/2027-01-01/resources/contracts/contract_versions/{id}` | `contracts` | Updates a Contract version |
| `client.contracts.contracts.list()` | `api.contracts.contract.list` | GET | `/api/2027-01-01/resources/contracts/contracts` | `contracts` | Reads all Contracts |
| `client.contracts.contracts.addActivityPeriod` | — | POST | `/api/2027-01-01/resources/contracts/contracts/add_activity_period` | `contracts` | Add an activity period to a permanent seasonal contract. |
| `client.contracts.contracts.createPermanentSeasonalContract` | — | POST | `/api/2027-01-01/resources/contracts/contracts/create_permanent_seasonal_contract` | `contracts` | Create a permanent seasonal contract. |
| `client.contracts.contracts.endActivityPeriod` | — | POST | `/api/2027-01-01/resources/contracts/contracts/end_activity_period` | `contracts` | End the activity period of a permanent seasonal contract. |
| `client.contracts.contracts.startActivityPeriod` | — | POST | `/api/2027-01-01/resources/contracts/contracts/start_activity_period` | `contracts` | Start a new activity period of a permanent seasonal contract. |
| `client.contracts.contracts.get({ path: { id } })` | `api.contracts.contract.get(id:)` | GET | `/api/2027-01-01/resources/contracts/contracts/{id}` | `contracts` | Reads a single Contract |
| `client.contracts.employments.list()` | — | GET | `/api/2027-01-01/resources/contracts/employments` | `contracts` | Reads all Employments |
| `client.contracts.employments.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/contracts/employments/{id}` | `contracts` | Reads a single Employment |
| `client.contracts.frenchContractTypes.list()` | `api.contracts.french_contract_type.list` | GET | `/api/2027-01-01/resources/contracts/french_contract_types` | `contracts` | Reads all French contract types |
| `client.contracts.frenchContractTypes.get({ path: { id } })` | `api.contracts.french_contract_type.get(id:)` | GET | `/api/2027-01-01/resources/contracts/french_contract_types/{id}` | `contracts` | Reads a single French contract type |
| `client.contracts.germanContractTypes.list()` | `api.contracts.german_contract_type.list` | GET | `/api/2027-01-01/resources/contracts/german_contract_types` | `contracts` | Reads all German contract types |
| `client.contracts.germanContractTypes.get({ path: { id } })` | `api.contracts.german_contract_type.get(id:)` | GET | `/api/2027-01-01/resources/contracts/german_contract_types/{id}` | `contracts` | Reads a single German contract type |
| `client.contracts.legalEntityChanges.create({ body })` | `api.contracts.legal_entity_change.create` | POST | `/api/2027-01-01/resources/contracts/legal_entity_changes` | `contracts` | Move an employee to another legal entity. |
| `client.contracts.materializedTemplates.list()` | `api.contracts.materialized_template.list(company_id:, template_type:, include_archived:)` | GET | `/api/2027-01-01/resources/contracts/materialized_templates` | `contracts` | Reads all Materialized templates |
| `client.contracts.portugueseContractTypes.list()` | `api.contracts.portuguese_contract_type.list` | GET | `/api/2027-01-01/resources/contracts/portuguese_contract_types` | `contracts` | Reads all Portuguese contract types |
| `client.contracts.portugueseContractTypes.get({ path: { id } })` | `api.contracts.portuguese_contract_type.get(id:)` | GET | `/api/2027-01-01/resources/contracts/portuguese_contract_types/{id}` | `contracts` | Reads a single Portuguese contract type |
| `client.contracts.referenceContracts.list()` | `api.contracts.reference_contract.list(job_catalog_tree_node_uuids:)` | GET | `/api/2027-01-01/resources/contracts/reference_contracts` | `contracts` | Reads all Reference contracts |
| `client.contracts.spanishContractTypes.list()` | `api.contracts.spanish_contract_type.list` | GET | `/api/2027-01-01/resources/contracts/spanish_contract_types` | `contracts` | Reads all Spanish contract types |
| `client.contracts.spanishContractTypes.create({ body })` | `api.contracts.spanish_contract_type.create` | POST | `/api/2027-01-01/resources/contracts/spanish_contract_types` | `contracts` | Creates a Spanish contract type |
| `client.contracts.spanishContractTypes.get({ path: { id } })` | `api.contracts.spanish_contract_type.get(id:)` | GET | `/api/2027-01-01/resources/contracts/spanish_contract_types/{id}` | `contracts` | Reads a single Spanish contract type |
| `client.contracts.spanishEducationLevels.list()` | `api.contracts.spanish_education_level.list` | GET | `/api/2027-01-01/resources/contracts/spanish_education_levels` | `contracts` | Reads all Spanish education levels |
| `client.contracts.spanishEducationLevels.create({ body })` | `api.contracts.spanish_education_level.create` | POST | `/api/2027-01-01/resources/contracts/spanish_education_levels` | `contracts` | Creates a Spanish education level |
| `client.contracts.spanishEducationLevels.get({ path: { id } })` | `api.contracts.spanish_education_level.get(id:)` | GET | `/api/2027-01-01/resources/contracts/spanish_education_levels/{id}` | `contracts` | Reads a single Spanish education level |
| `client.contracts.spanishProfessionalCategories.list()` | `api.contracts.spanish_professional_category.list` | GET | `/api/2027-01-01/resources/contracts/spanish_professional_categories` | `contracts` | Reads all Spanish professional categories |
| `client.contracts.spanishProfessionalCategories.create({ body })` | `api.contracts.spanish_professional_category.create` | POST | `/api/2027-01-01/resources/contracts/spanish_professional_categories` | `contracts` | Creates a Spanish professional category |
| `client.contracts.spanishProfessionalCategories.get({ path: { id } })` | `api.contracts.spanish_professional_category.get(id:)` | GET | `/api/2027-01-01/resources/contracts/spanish_professional_categories/{id}` | `contracts` | Reads a single Spanish professional category |
| `client.contracts.spanishWorkingDayTypes.list()` | `api.contracts.spanish_working_day_type.list` | GET | `/api/2027-01-01/resources/contracts/spanish_working_day_types` | `contracts` | Reads all Spanish working day types |
| `client.contracts.spanishWorkingDayTypes.create({ body })` | `api.contracts.spanish_working_day_type.create` | POST | `/api/2027-01-01/resources/contracts/spanish_working_day_types` | `contracts` | Creates a Spanish working day type |
| `client.contracts.spanishWorkingDayTypes.get({ path: { id } })` | `api.contracts.spanish_working_day_type.get(id:)` | GET | `/api/2027-01-01/resources/contracts/spanish_working_day_types/{id}` | `contracts` | Reads a single Spanish working day type |
| `client.contracts.taxonomies.list()` | `api.contracts.taxonomy.list` | GET | `/api/2027-01-01/resources/contracts/taxonomies` | `contracts` | Reads all Taxonomies |
| `client.contracts.taxonomies.get({ path: { id } })` | `api.contracts.taxonomy.get(id:)` | GET | `/api/2027-01-01/resources/contracts/taxonomies/{id}` | `contracts` | Reads a single Taxonomy |

## cost_centers

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.costCenters.resourceDistributions.list()` | — | GET | `/api/2027-01-01/resources/cost_centers/resource_distributions` | `finance` | Reads all Resource distributions |

## custom_fields

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.customFields.fields.list()` | `api.custom_fields.field.list` | GET | `/api/2027-01-01/resources/custom_fields/fields` | `custom_fields` | Reads all Fields |
| `client.customFields.fields.create({ body })` | `api.custom_fields.field.create` | POST | `/api/2027-01-01/resources/custom_fields/fields` | `custom_fields` | Creates a Field |
| `client.customFields.fields.delete({ path: { id } })` | `api.custom_fields.field.delete(id:)` | DELETE | `/api/2027-01-01/resources/custom_fields/fields/{id}` | `custom_fields` | Deletes a Field |
| `client.customFields.fields.get({ path: { id } })` | `api.custom_fields.field.get(id:)` | GET | `/api/2027-01-01/resources/custom_fields/fields/{id}` | `custom_fields` | Reads a single Field |
| `client.customFields.options.list()` | `api.custom_fields.option.list` | GET | `/api/2027-01-01/resources/custom_fields/options` | `custom_fields` | Reads all Options |
| `client.customFields.options.create({ body })` | `api.custom_fields.option.create` | POST | `/api/2027-01-01/resources/custom_fields/options` | `custom_fields` | Creates an Option |
| `client.customFields.options.get({ path: { id } })` | `api.custom_fields.option.get(id:)` | GET | `/api/2027-01-01/resources/custom_fields/options/{id}` | `custom_fields` | Reads a single Option |
| `client.customFields.resourceFields.list()` | `api.custom_fields.resource_field.list` | GET | `/api/2027-01-01/resources/custom_fields/resource_fields` | `custom_fields` | Reads all Resource fields |
| `client.customFields.resourceFields.create({ body })` | `api.custom_fields.resource_field.create` | POST | `/api/2027-01-01/resources/custom_fields/resource_fields` | `custom_fields` | Creates a Resource field |
| `client.customFields.resourceFields.get({ path: { id } })` | `api.custom_fields.resource_field.get(id:)` | GET | `/api/2027-01-01/resources/custom_fields/resource_fields/{id}` | `custom_fields` | Reads a single Resource field |
| `client.customFields.values.list()` | `api.custom_fields.value.list` | GET | `/api/2027-01-01/resources/custom_fields/values` | `custom_fields` | Reads all Values |
| `client.customFields.values.create({ body })` | `api.custom_fields.value.create` | POST | `/api/2027-01-01/resources/custom_fields/values` | `custom_fields` | Creates a Value |
| `client.customFields.values.get({ path: { id } })` | `api.custom_fields.value.get(id:)` | GET | `/api/2027-01-01/resources/custom_fields/values/{id}` | `custom_fields` | Reads a single Value |
| `client.customFields.values.update({ path: { id }, body })` | `api.custom_fields.value.update(id:)` | PUT | `/api/2027-01-01/resources/custom_fields/values/{id}` | `custom_fields` | Updates a Value |

## custom_resources

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.customResources.resources.list()` | `api.custom_resources.resource.list` | GET | `/api/2027-01-01/resources/custom_resources/resources` | API key only | Reads all Resources |
| `client.customResources.resources.get({ path: { id } })` | `api.custom_resources.resource.get(id:)` | GET | `/api/2027-01-01/resources/custom_resources/resources/{id}` | API key only | Reads a single Resource |
| `client.customResources.schemas.list()` | `api.custom_resources.schema.list` | GET | `/api/2027-01-01/resources/custom_resources/schemas` | `custom_fields` | Reads all Schemas |
| `client.customResources.schemas.create({ body })` | `api.custom_resources.schema.create` | POST | `/api/2027-01-01/resources/custom_resources/schemas` | `custom_fields` | Creates a Schema |
| `client.customResources.schemas.get({ path: { id } })` | `api.custom_resources.schema.get(id:)` | GET | `/api/2027-01-01/resources/custom_resources/schemas/{id}` | `custom_fields` | Reads a single Schema |
| `client.customResources.values.list()` | `api.custom_resources.value.list` | GET | `/api/2027-01-01/resources/custom_resources/values` | `custom_fields` | Reads all Values |
| `client.customResources.values.create({ body })` | `api.custom_resources.value.create` | POST | `/api/2027-01-01/resources/custom_resources/values` | `custom_fields` | Creates a Value |
| `client.customResources.values.get({ path: { id } })` | `api.custom_resources.value.get(id:)` | GET | `/api/2027-01-01/resources/custom_resources/values/{id}` | `custom_fields` | Reads a single Value |

## documents

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.documents.documents.list()` | `api.documents.document.list(by_pending_assignment:, by_trash_bin:)` | GET | `/api/2027-01-01/resources/documents/documents` | `documents` | Reads all Documents |
| `client.documents.documents.create({ body })` | `api.documents.document.create(public:, space:, is_pending_assignment:, file:, author_id:, company_id:, signee_ids:, request_esignature:)` | POST | `/api/2027-01-01/resources/documents/documents` | `documents` | Creates a Document |
| `client.documents.documents.moveToTrashBin` | `api.documents.document.move_to_trash_bin` | POST | `/api/2027-01-01/resources/documents/documents/move_to_trash_bin` | `documents` | Move to trash bins a Document |
| `client.documents.documents.restoreFromTrashBin` | `api.documents.document.restore_from_trash_bin` | POST | `/api/2027-01-01/resources/documents/documents/restore_from_trash_bin` | `documents` | Restore from trash bins a Document |
| `client.documents.documents.delete({ path: { id } })` | `api.documents.document.delete(id:)` | DELETE | `/api/2027-01-01/resources/documents/documents/{id}` | `documents` | Deletes a Document |
| `client.documents.documents.get({ path: { id } })` | `api.documents.document.get(id:)` | GET | `/api/2027-01-01/resources/documents/documents/{id}` | `documents` | Reads a single Document |
| `client.documents.documents.update({ path: { id }, body })` | `api.documents.document.update(id:)` | PUT | `/api/2027-01-01/resources/documents/documents/{id}` | `documents` | Updates a Document |
| `client.documents.downloadUrls.bulkCreate` | `api.documents.download_url.bulk_create` | POST | `/api/2027-01-01/resources/documents/download_urls/bulk_create` | `documents` | Bulk creates a Download url |
| `client.documents.folders.list()` | `api.documents.folder.list` | GET | `/api/2027-01-01/resources/documents/folders` | `documents` | Reads all Folders |
| `client.documents.folders.create({ body })` | `api.documents.folder.create` | POST | `/api/2027-01-01/resources/documents/folders` | `documents` | Creates a Folder |
| `client.documents.folders.get({ path: { id } })` | `api.documents.folder.get(id:)` | GET | `/api/2027-01-01/resources/documents/folders/{id}` | `documents` | Reads a single Folder |
| `client.documents.folders.update({ path: { id }, body })` | `api.documents.folder.update(id:)` | PUT | `/api/2027-01-01/resources/documents/folders/{id}` | `documents` | Updates a Folder |

## employee_secondary_managers

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.employeeSecondaryManagers.employeeSecondaryManagers.list()` | — | GET | `/api/2027-01-01/resources/employee_secondary_managers/employee_secondary_managers` | `employees` | Reads all Employee secondary managers |
| `client.employeeSecondaryManagers.employeeSecondaryManagers.create({ body })` | — | POST | `/api/2027-01-01/resources/employee_secondary_managers/employee_secondary_managers` | `employees` | Creates an Employee secondary manager |
| `client.employeeSecondaryManagers.employeeSecondaryManagers.delete({ path: { id } })` | — | DELETE | `/api/2027-01-01/resources/employee_secondary_managers/employee_secondary_managers/{id}` | `employees` | Deletes an Employee secondary manager |
| `client.employeeSecondaryManagers.employeeSecondaryManagers.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/employee_secondary_managers/employee_secondary_managers/{id}` | `employees` | Reads a single Employee secondary manager |

## employee_updates

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.employeeUpdates.absences.list()` | `api.employee_updates.absence.list` | GET | `/api/2027-01-01/resources/employee_updates/absences` | `employee_updates` | Reads all Absences |
| `client.employeeUpdates.absences.get({ path: { id } })` | `api.employee_updates.absence.get(id:)` | GET | `/api/2027-01-01/resources/employee_updates/absences/{id}` | `employee_updates` | Reads a single Absence |
| `client.employeeUpdates.contractChanges.list()` | `api.employee_updates.contract_change.list` | GET | `/api/2027-01-01/resources/employee_updates/contract_changes` | `employee_updates` | Reads all Contract changes |
| `client.employeeUpdates.contractChanges.get({ path: { id } })` | `api.employee_updates.contract_change.get(id:)` | GET | `/api/2027-01-01/resources/employee_updates/contract_changes/{id}` | `employee_updates` | Reads a single Contract change |
| `client.employeeUpdates.newHires.list()` | `api.employee_updates.new_hire.list` | GET | `/api/2027-01-01/resources/employee_updates/new_hires` | `employee_updates` | Reads all New hires |
| `client.employeeUpdates.newHires.get({ path: { id } })` | `api.employee_updates.new_hire.get(id:)` | GET | `/api/2027-01-01/resources/employee_updates/new_hires/{id}` | `employee_updates` | Reads a single New hire |
| `client.employeeUpdates.personalChanges.list()` | `api.employee_updates.personal_change.list` | GET | `/api/2027-01-01/resources/employee_updates/personal_changes` | `employee_updates` | Reads all Personal changes |
| `client.employeeUpdates.personalChanges.get({ path: { id } })` | `api.employee_updates.personal_change.get(id:)` | GET | `/api/2027-01-01/resources/employee_updates/personal_changes/{id}` | `employee_updates` | Reads a single Personal change |
| `client.employeeUpdates.summaries.list()` | `api.employee_updates.summary.list` | GET | `/api/2027-01-01/resources/employee_updates/summaries` | `employee_updates` | Reads all Summaries |
| `client.employeeUpdates.summaries.get({ path: { id } })` | `api.employee_updates.summary.get(id:)` | GET | `/api/2027-01-01/resources/employee_updates/summaries/{id}` | `employee_updates` | Reads a single Summary |
| `client.employeeUpdates.terminations.list()` | `api.employee_updates.termination.list` | GET | `/api/2027-01-01/resources/employee_updates/terminations` | `employee_updates` | Reads all Terminations |
| `client.employeeUpdates.terminations.get({ path: { id } })` | `api.employee_updates.termination.get(id:)` | GET | `/api/2027-01-01/resources/employee_updates/terminations/{id}` | `employee_updates` | Reads a single Termination |

## employees

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.employees.employeeGroups.list()` | — | GET | `/api/2027-01-01/resources/employees/employee_groups` | `company_legal_entities` | Reads all Employee groups |
| `client.employees.employeeGroups.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/employees/employee_groups/{id}` | `company_legal_entities` | Reads a single Employee group |
| `client.employees.employees.list()` | `api.employees.employee.list(only_active:, only_managers:)` | GET | `/api/2027-01-01/resources/employees/employees` | `employees` | Reads all Employees |
| `client.employees.employees.createWithContract` | `api.employees.employee.create_with_contract` | POST | `/api/2027-01-01/resources/employees/employees/create_with_contract` | `employees` | Create with contracts an Employee |
| `client.employees.employees.invite` | `api.employees.employee.invite` | POST | `/api/2027-01-01/resources/employees/employees/invite` | `employees` | Invites an Employee |
| `client.employees.employees.setRegularAccessStartDate` | `api.employees.employee.set_regular_access_start_date` | POST | `/api/2027-01-01/resources/employees/employees/set_regular_access_start_date` | `employees` | Set regular access start dates an Employee |
| `client.employees.employees.terminate` | `api.employees.employee.terminate` | POST | `/api/2027-01-01/resources/employees/employees/terminate` | `employees` | Terminates an Employee |
| `client.employees.employees.unterminate` | `api.employees.employee.unterminate` | POST | `/api/2027-01-01/resources/employees/employees/unterminate` | `employees` | Unterminates an Employee |
| `client.employees.employees.get({ path: { id } })` | `api.employees.employee.get(id:)` | GET | `/api/2027-01-01/resources/employees/employees/{id}` | `employees` | Reads a single Employee |
| `client.employees.employees.update({ path: { id }, body })` | `api.employees.employee.update(id:)` | PUT | `/api/2027-01-01/resources/employees/employees/{id}` | `employees` | Updates an Employee |

## expenses

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.expenses.expensables.list()` | `api.expenses.expensable.list(include_grouped:, include_attachments:, include_manual_drafts:)` | GET | `/api/2027-01-01/resources/expenses/expensables` | `expenses` | Reads all Expensables |
| `client.expenses.expensables.bulkSetToPaid` | `api.expenses.expensable.bulk_set_to_paid` | POST | `/api/2027-01-01/resources/expenses/expensables/bulk_set_to_paid` | `expenses` | Bulk set to paids an Expensable |
| `client.expenses.expensables.createExternal` | — | POST | `/api/2027-01-01/resources/expenses/expensables/create_external` | `expenses` | Create an expense from external spend |
| `client.expenses.expensables.updateReimbursableAmount` | `api.expenses.expensable.update_reimbursable_amount` | POST | `/api/2027-01-01/resources/expenses/expensables/update_reimbursable_amount` | `expenses` | Update reimbursable amount on an expensable |
| `client.expenses.expensables.get({ path: { id } })` | `api.expenses.expensable.get(id:)` | GET | `/api/2027-01-01/resources/expenses/expensables/{id}` | `expenses` | Reads a single Expensable |
| `client.expenses.expenses.list()` | `api.expenses.expense.list(include_manual_drafts:, include_attachments:)` | GET | `/api/2027-01-01/resources/expenses/expenses` | `expenses` | Reads all Expenses |
| `client.expenses.expenses.get({ path: { id } })` | `api.expenses.expense.get(id:)` | GET | `/api/2027-01-01/resources/expenses/expenses/{id}` | `expenses` | Reads a single Expense |
| `client.expenses.mileages.list()` | `api.expenses.mileage.list(include_manual_drafts:, include_attachments:)` | GET | `/api/2027-01-01/resources/expenses/mileages` | `expenses` | Reads all Mileages |
| `client.expenses.mileages.get({ path: { id } })` | `api.expenses.mileage.get(id:)` | GET | `/api/2027-01-01/resources/expenses/mileages/{id}` | `expenses` | Reads a single Mileage |
| `client.expenses.perDiems.list()` | `api.expenses.per_diem.list` | GET | `/api/2027-01-01/resources/expenses/per_diems` | `expenses` | Reads all Per diems |
| `client.expenses.perDiems.get({ path: { id } })` | `api.expenses.per_diem.get(id:)` | GET | `/api/2027-01-01/resources/expenses/per_diems/{id}` | `expenses` | Reads a single Per diem |

## finance

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.finance.accountingSettings.list()` | `api.finance.accounting_setting.list` | GET | `/api/2027-01-01/resources/finance/accounting_settings` | `finance` | Reads all Accounting settings |
| `client.finance.accountingSettings.upsert` | `api.finance.accounting_setting.upsert` | POST | `/api/2027-01-01/resources/finance/accounting_settings/upsert` | `finance` | Upserts an Accounting setting |
| `client.finance.accountingSettings.get({ path: { id } })` | `api.finance.accounting_setting.get(id:)` | GET | `/api/2027-01-01/resources/finance/accounting_settings/{id}` | `finance` | Reads a single Accounting setting |
| `client.finance.accounts.list()` | `api.finance.account.list` | GET | `/api/2027-01-01/resources/finance/accounts` | `finance` | Reads all Accounts |
| `client.finance.accounts.create({ body })` | `api.finance.account.create` | POST | `/api/2027-01-01/resources/finance/accounts` | `finance` | Creates an Account |
| `client.finance.accounts.get({ path: { id } })` | `api.finance.account.get(id:)` | GET | `/api/2027-01-01/resources/finance/accounts/{id}` | `finance` | Reads a single Account |
| `client.finance.accounts.update({ path: { id }, body })` | `api.finance.account.update(id:)` | PUT | `/api/2027-01-01/resources/finance/accounts/{id}` | `finance` | Updates an Account |
| `client.finance.budgetOptions.list()` | `api.finance.budget_option.list(include_inactive:, include_archived:)` | GET | `/api/2027-01-01/resources/finance/budget_options` | `finance` | Reads all Budget options |
| `client.finance.budgetOptions.get({ path: { id } })` | `api.finance.budget_option.get(id:)` | GET | `/api/2027-01-01/resources/finance/budget_options/{id}` | `finance` | Reads a single Budget option |
| `client.finance.categories.list()` | `api.finance.category.list(category_level:, type:, statuses:)` | GET | `/api/2027-01-01/resources/finance/categories` | `finance` | Reads all Categories |
| `client.finance.categories.get({ path: { id } })` | `api.finance.category.get(id:)` | GET | `/api/2027-01-01/resources/finance/categories/{id}` | `finance` | Reads a single Category |
| `client.finance.contacts.list()` | `api.finance.contact.list` | GET | `/api/2027-01-01/resources/finance/contacts` | `finance` | Reads all Contacts |
| `client.finance.contacts.create({ body })` | `api.finance.contact.create` | POST | `/api/2027-01-01/resources/finance/contacts` | `finance` | Creates a Contact |
| `client.finance.contacts.get({ path: { id } })` | `api.finance.contact.get(id:)` | GET | `/api/2027-01-01/resources/finance/contacts/{id}` | `finance` | Reads a single Contact |
| `client.finance.contacts.update({ path: { id }, body })` | `api.finance.contact.update(id:)` | PUT | `/api/2027-01-01/resources/finance/contacts/{id}` | `finance` | Updates a Contact |
| `client.finance.costCenterMemberships.list()` | `api.finance.cost_center_membership.list` | GET | `/api/2027-01-01/resources/finance/cost_center_memberships` | `finance` | Reads all Cost center memberships |
| `client.finance.costCenterMemberships.bulkCreateUpdate` | `api.finance.cost_center_membership.bulk_create_update` | POST | `/api/2027-01-01/resources/finance/cost_center_memberships/bulk_create_update` | `finance` | Bulk create updates a Cost center membership |
| `client.finance.costCenters.list()` | `api.finance.cost_center.list` | GET | `/api/2027-01-01/resources/finance/cost_centers` | `finance` | Reads all Cost centers |
| `client.finance.costCenters.create({ body })` | `api.finance.cost_center.create` | POST | `/api/2027-01-01/resources/finance/cost_centers` | `finance` | Creates a Cost center |
| `client.finance.costCenters.edit` | `api.finance.cost_center.edit` | POST | `/api/2027-01-01/resources/finance/cost_centers/edit` | `finance` | Edits a Cost center |
| `client.finance.costCenters.delete({ path: { id } })` | `api.finance.cost_center.delete(id:)` | DELETE | `/api/2027-01-01/resources/finance/cost_centers/{id}` | `finance` | Deletes a Cost center |
| `client.finance.costCenters.get({ path: { id } })` | `api.finance.cost_center.get(id:)` | GET | `/api/2027-01-01/resources/finance/cost_centers/{id}` | `finance` | Reads a single Cost center |
| `client.finance.financialDocumentLineItems.list()` | — | GET | `/api/2027-01-01/resources/finance/financial_document_line_items` | `finance` | Reads all Financial document line items |
| `client.finance.financialDocumentLineItems.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/finance/financial_document_line_items/{id}` | `finance` | Reads a single Financial document line item |
| `client.finance.financialDocuments.list()` | `api.finance.financial_document.list` | GET | `/api/2027-01-01/resources/finance/financial_documents` | `finance` | Reads all Financial documents |
| `client.finance.financialDocuments.create({ body })` | `api.finance.financial_document.create(company_id:, document_type:, file:)` | POST | `/api/2027-01-01/resources/finance/financial_documents` | `finance` | Creates a Financial document |
| `client.finance.financialDocuments.get({ path: { id } })` | `api.finance.financial_document.get(id:)` | GET | `/api/2027-01-01/resources/finance/financial_documents/{id}` | `finance` | Reads a single Financial document |
| `client.finance.financialDocuments.update({ path: { id }, body })` | `api.finance.financial_document.update(id:)` | PUT | `/api/2027-01-01/resources/finance/financial_documents/{id}` | `finance` | Updates a Financial document |
| `client.finance.journalEntries.list()` | `api.finance.journal_entry.list` | GET | `/api/2027-01-01/resources/finance/journal_entries` | `finance` | Reads all Journal entries |
| `client.finance.journalEntries.create({ body })` | `api.finance.journal_entry.create` | POST | `/api/2027-01-01/resources/finance/journal_entries` | `finance` | Creates a Journal entry |
| `client.finance.journalEntries.get({ path: { id } })` | `api.finance.journal_entry.get(id:)` | GET | `/api/2027-01-01/resources/finance/journal_entries/{id}` | `finance` | Reads a single Journal entry |
| `client.finance.journalLines.list()` | `api.finance.journal_line.list` | GET | `/api/2027-01-01/resources/finance/journal_lines` | `finance` | Reads all Journal lines |
| `client.finance.journalLines.get({ path: { id } })` | `api.finance.journal_line.get(id:)` | GET | `/api/2027-01-01/resources/finance/journal_lines/{id}` | `finance` | Reads a single Journal line |
| `client.finance.ledgerAccountResources.list()` | `api.finance.ledger_account_resource.list` | GET | `/api/2027-01-01/resources/finance/ledger_account_resources` | `finance` | Reads all Ledger account resources |
| `client.finance.ledgerAccountResources.upsert` | `api.finance.ledger_account_resource.upsert` | POST | `/api/2027-01-01/resources/finance/ledger_account_resources/upsert` | API key only | Upserts a Ledger account resource |
| `client.finance.ledgerAccountResources.get({ path: { id } })` | `api.finance.ledger_account_resource.get(id:)` | GET | `/api/2027-01-01/resources/finance/ledger_account_resources/{id}` | `finance` | Reads a single Ledger account resource |
| `client.finance.taxCodes.list()` | — | GET | `/api/2027-01-01/resources/finance/tax_codes` | `finance` | Reads all Tax codes |
| `client.finance.taxCodes.create({ body })` | — | POST | `/api/2027-01-01/resources/finance/tax_codes` | `finance` | Creates a Tax code |
| `client.finance.taxCodes.delete({ path: { id } })` | — | DELETE | `/api/2027-01-01/resources/finance/tax_codes/{id}` | `finance` | Deletes a Tax code |
| `client.finance.taxCodes.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/finance/tax_codes/{id}` | `finance` | Reads a single Tax code |
| `client.finance.taxCodes.update({ path: { id }, body })` | — | PUT | `/api/2027-01-01/resources/finance/tax_codes/{id}` | `finance` | Updates a Tax code |
| `client.finance.taxRates.list()` | `api.finance.tax_rate.list` | GET | `/api/2027-01-01/resources/finance/tax_rates` | `finance` | Reads all Tax rates |
| `client.finance.taxRates.create({ body })` | `api.finance.tax_rate.create` | POST | `/api/2027-01-01/resources/finance/tax_rates` | `finance` | Creates a Tax rate |
| `client.finance.taxRates.get({ path: { id } })` | `api.finance.tax_rate.get(id:)` | GET | `/api/2027-01-01/resources/finance/tax_rates/{id}` | `finance` | Reads a single Tax rate |
| `client.finance.taxRates.update({ path: { id }, body })` | `api.finance.tax_rate.update(id:)` | PUT | `/api/2027-01-01/resources/finance/tax_rates/{id}` | API key only | Updates a Tax rate |
| `client.finance.taxTypes.list()` | `api.finance.tax_type.list` | GET | `/api/2027-01-01/resources/finance/tax_types` | `finance` | Reads all Tax types |
| `client.finance.taxTypes.create({ body })` | `api.finance.tax_type.create` | POST | `/api/2027-01-01/resources/finance/tax_types` | `finance` | Creates a Tax type |
| `client.finance.taxTypes.get({ path: { id } })` | `api.finance.tax_type.get(id:)` | GET | `/api/2027-01-01/resources/finance/tax_types/{id}` | `finance` | Reads a single Tax type |
| `client.finance.taxTypes.update({ path: { id }, body })` | `api.finance.tax_type.update(id:)` | PUT | `/api/2027-01-01/resources/finance/tax_types/{id}` | API key only | Updates a Tax type |

## goals

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.goals.goals.list()` | — | GET | `/api/2027-01-01/resources/goals/goals` | `performance` | Reads all Goals |
| `client.goals.goals.bulkUpdateProgress` | — | POST | `/api/2027-01-01/resources/goals/goals/bulk_update_progress` | `performance` | Records the progress of several goals |
| `client.goals.goals.updateProgress` | — | POST | `/api/2027-01-01/resources/goals/goals/update_progress` | `performance` | Records a goal's progress |
| `client.goals.goals.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/goals/goals/{id}` | `performance` | Reads a single Goal |
| `client.goals.targetPeriods.list()` | — | GET | `/api/2027-01-01/resources/goals/target_periods` | `performance` | Reads all Target periods |
| `client.goals.targetPeriods.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/goals/target_periods/{id}` | `performance` | Reads a single Target period |

## holidays

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.holidays.companyHolidays.list()` | `api.holidays.company_holiday.list` | GET | `/api/2027-01-01/resources/holidays/company_holidays` | `company_holidays` | Reads all Company holidays |
| `client.holidays.companyHolidays.get({ path: { id } })` | `api.holidays.company_holiday.get(id:)` | GET | `/api/2027-01-01/resources/holidays/company_holidays/{id}` | `company_holidays` | Reads a single Company holiday |

## integrations

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.integrations.syncRunOutputs.create({ body })` | `api.integrations.sync_run_output.create(sync_run_id:, file:, file_name:)` | POST | `/api/2027-01-01/resources/integrations/sync_run_outputs` | none | Creates a Sync run output |
| `client.integrations.syncRuns.list()` | `api.integrations.sync_run.list(marketplace_integration_uuid:, created_at_gteq:)` | GET | `/api/2027-01-01/resources/integrations/sync_runs` | none | Reads all Sync runs |
| `client.integrations.syncRuns.create({ body })` | `api.integrations.sync_run.create` | POST | `/api/2027-01-01/resources/integrations/sync_runs` | none | Creates a Sync run |
| `client.integrations.syncRuns.get({ path: { id } })` | `api.integrations.sync_run.get(id:)` | GET | `/api/2027-01-01/resources/integrations/sync_runs/{id}` | none | Reads a single Sync run |
| `client.integrations.syncableStates.list()` | `api.integrations.syncable_state.list` | GET | `/api/2027-01-01/resources/integrations/syncable_states` | none | Reads all Syncable states |
| `client.integrations.syncableStates.get({ path: { id } })` | `api.integrations.syncable_state.get(id:)` | GET | `/api/2027-01-01/resources/integrations/syncable_states/{id}` | none | Reads a single Syncable state |
| `client.integrations.syncableSyncRuns.list()` | `api.integrations.syncable_sync_run.list` | GET | `/api/2027-01-01/resources/integrations/syncable_sync_runs` | none | Reads all Syncable sync runs |
| `client.integrations.syncableSyncRuns.bulkUpsert` | `api.integrations.syncable_sync_run.bulk_upsert` | POST | `/api/2027-01-01/resources/integrations/syncable_sync_runs/bulk_upsert` | none | Bulk upserts a Syncable sync run |
| `client.integrations.syncableSyncRuns.get({ path: { id } })` | `api.integrations.syncable_sync_run.get(id:)` | GET | `/api/2027-01-01/resources/integrations/syncable_sync_runs/{id}` | none | Reads a single Syncable sync run |
| `client.integrations.syncableSyncRuns.update({ path: { id }, body })` | `api.integrations.syncable_sync_run.update(id:)` | PUT | `/api/2027-01-01/resources/integrations/syncable_sync_runs/{id}` | none | Updates a Syncable sync run |

## integrations_datev_lauds

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.integrationsDatevLauds.occupationJobs.list()` | — | GET | `/api/2027-01-01/resources/integrations_datev_lauds/occupation_jobs` | `integrations` | Reads all Occupation jobs |

## integrations_messaging

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.integrationsMessaging.businessNumbers.list()` | — | GET | `/api/2027-01-01/resources/integrations_messaging/business_numbers` | `messaging` | Reads all Business numbers |
| `client.integrationsMessaging.businessNumbers.upsert` | — | POST | `/api/2027-01-01/resources/integrations_messaging/business_numbers/upsert` | `messaging` | Store the number the company connected |
| `client.integrationsMessaging.businessNumbers.delete({ path: { id } })` | — | DELETE | `/api/2027-01-01/resources/integrations_messaging/business_numbers/{id}` | `messaging` | Deletes a Business number |
| `client.integrationsMessaging.messages.recordInbound` | — | POST | `/api/2027-01-01/resources/integrations_messaging/messages/record_inbound` | `messaging` | Record inbounds a Message |
| `client.integrationsMessaging.messages.recordStatus` | — | POST | `/api/2027-01-01/resources/integrations_messaging/messages/record_status` | `messaging` | Record the delivery status of a Message |

## it_management

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.itManagement.assetCategories.list()` | `api.it_management.asset_category.list` | GET | `/api/2027-01-01/resources/it_management/asset_categories` | `it_management` | Reads all Asset categories |
| `client.itManagement.assetCategories.get({ path: { id } })` | `api.it_management.asset_category.get(id:)` | GET | `/api/2027-01-01/resources/it_management/asset_categories/{id}` | `it_management` | Reads a single Asset category |
| `client.itManagement.itAssetModels.list()` | `api.it_management.it_asset_model.list` | GET | `/api/2027-01-01/resources/it_management/it_asset_models` | `it_management` | Reads all It asset models |
| `client.itManagement.itAssetModels.create({ body })` | `api.it_management.it_asset_model.create` | POST | `/api/2027-01-01/resources/it_management/it_asset_models` | `it_management` | Creates an It asset model |
| `client.itManagement.itAssetModels.get({ path: { id } })` | `api.it_management.it_asset_model.get(id:)` | GET | `/api/2027-01-01/resources/it_management/it_asset_models/{id}` | `it_management` | Reads a single It asset model |
| `client.itManagement.itAssetModels.update({ path: { id }, body })` | `api.it_management.it_asset_model.update(id:)` | PUT | `/api/2027-01-01/resources/it_management/it_asset_models/{id}` | `it_management` | Updates an It asset model |
| `client.itManagement.itAssets.list()` | `api.it_management.it_asset.list` | GET | `/api/2027-01-01/resources/it_management/it_assets` | `it_management` | Reads all It assets |
| `client.itManagement.itAssets.create({ body })` | `api.it_management.it_asset.create` | POST | `/api/2027-01-01/resources/it_management/it_assets` | `it_management` | Creates an It asset |
| `client.itManagement.itAssets.delete({ path: { id } })` | `api.it_management.it_asset.delete(id:)` | DELETE | `/api/2027-01-01/resources/it_management/it_assets/{id}` | `it_management` | Deletes an It asset |
| `client.itManagement.itAssets.get({ path: { id } })` | `api.it_management.it_asset.get(id:)` | GET | `/api/2027-01-01/resources/it_management/it_assets/{id}` | `it_management` | Reads a single It asset |
| `client.itManagement.itAssets.update({ path: { id }, body })` | `api.it_management.it_asset.update(id:)` | PUT | `/api/2027-01-01/resources/it_management/it_assets/{id}` | `it_management` | Updates an It asset |

## job_catalog

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.jobCatalog.levels.list()` | `api.job_catalog.level.list` | GET | `/api/2027-01-01/resources/job_catalog/levels` | `job_catalog` | Reads all Levels |
| `client.jobCatalog.levels.get({ path: { id } })` | `api.job_catalog.level.get(id:)` | GET | `/api/2027-01-01/resources/job_catalog/levels/{id}` | `job_catalog` | Reads a single Level |
| `client.jobCatalog.nodeAttributes.list()` | `api.job_catalog.node_attribute.list(node_uuid:, attribute_types:)` | GET | `/api/2027-01-01/resources/job_catalog/node_attributes` | `job_catalog` | Reads all Node attributes |
| `client.jobCatalog.roles.list()` | `api.job_catalog.role.list` | GET | `/api/2027-01-01/resources/job_catalog/roles` | `job_catalog` | Reads all Roles |
| `client.jobCatalog.roles.get({ path: { id } })` | `api.job_catalog.role.get(id:)` | GET | `/api/2027-01-01/resources/job_catalog/roles/{id}` | `job_catalog` | Reads a single Role |
| `client.jobCatalog.treeNodes.list()` | `api.job_catalog.tree_node.list(node_type:)` | GET | `/api/2027-01-01/resources/job_catalog/tree_nodes` | `job_catalog` | Reads all Tree nodes |

## locations

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.locations.employeesLocations.list()` | — | GET | `/api/2027-01-01/resources/locations/employees_locations` | `company_locations` | List employee workplace assignments |
| `client.locations.employeesLocations.bulkAssign` | — | POST | `/api/2027-01-01/resources/locations/employees_locations/bulk_assign` | `company_locations` | Replace an employee's workplace assignments |
| `client.locations.employeesLocations.setAsDefault` | — | POST | `/api/2027-01-01/resources/locations/employees_locations/set_as_default` | `company_locations` | Set an employee's default workplace |
| `client.locations.employeesLocations.unassign` | — | POST | `/api/2027-01-01/resources/locations/employees_locations/unassign` | `company_locations` | Remove an employee's workplace assignment |
| `client.locations.employeesLocations.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/locations/employees_locations/{id}` | `company_locations` | List employee workplace assignments |
| `client.locations.locations.list()` | `api.locations.location.list` | GET | `/api/2027-01-01/resources/locations/locations` | `company_locations` | Reads all Locations |
| `client.locations.locations.create({ body })` | `api.locations.location.create` | POST | `/api/2027-01-01/resources/locations/locations` | `company_locations` | Creates a Location |
| `client.locations.locations.delete({ path: { id } })` | `api.locations.location.delete(id:)` | DELETE | `/api/2027-01-01/resources/locations/locations/{id}` | `company_locations` | Deletes a Location |
| `client.locations.locations.get({ path: { id } })` | `api.locations.location.get(id:)` | GET | `/api/2027-01-01/resources/locations/locations/{id}` | `company_locations` | Reads a single Location |
| `client.locations.locations.update({ path: { id }, body })` | `api.locations.location.update(id:)` | PUT | `/api/2027-01-01/resources/locations/locations/{id}` | `company_locations` | Updates a Location |
| `client.locations.workAreas.list()` | `api.locations.work_area.list(only_non_archived:)` | GET | `/api/2027-01-01/resources/locations/work_areas` | `company_locations` | Reads all Work areas |
| `client.locations.workAreas.create({ body })` | `api.locations.work_area.create` | POST | `/api/2027-01-01/resources/locations/work_areas` | `company_locations` | Creates a Work area |
| `client.locations.workAreas.archive` | `api.locations.work_area.archive` | POST | `/api/2027-01-01/resources/locations/work_areas/archive` | `company_locations` | Archives a Work area |
| `client.locations.workAreas.unarchive` | `api.locations.work_area.unarchive` | POST | `/api/2027-01-01/resources/locations/work_areas/unarchive` | `company_locations` | Unarchives a Work area |
| `client.locations.workAreas.get({ path: { id } })` | `api.locations.work_area.get(id:)` | GET | `/api/2027-01-01/resources/locations/work_areas/{id}` | `company_locations` | Reads a single Work area |
| `client.locations.workAreas.update({ path: { id }, body })` | `api.locations.work_area.update(id:)` | PUT | `/api/2027-01-01/resources/locations/work_areas/{id}` | `company_locations` | Updates a Work area |

## marketplace

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.marketplace.installationSettings.list()` | `api.marketplace.installation_setting.list(company_id:, integration_uuid:)` | GET | `/api/2027-01-01/resources/marketplace/installation_settings` | `marketplace` | Reads all Installation settings |
| `client.marketplace.installations.create({ body })` | `api.marketplace.installation.create` | POST | `/api/2027-01-01/resources/marketplace/installations` | `marketplace` | Creates an Installation |

## payroll

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.payroll.familySituations.list()` | `api.payroll.family_situation.list` | GET | `/api/2027-01-01/resources/payroll/family_situations` | `payroll` | Reads all Family situations |
| `client.payroll.familySituations.create({ body })` | `api.payroll.family_situation.create` | POST | `/api/2027-01-01/resources/payroll/family_situations` | API key only | Creates a Family situation |
| `client.payroll.familySituations.update({ path: { id }, body })` | `api.payroll.family_situation.update(id:)` | PUT | `/api/2027-01-01/resources/payroll/family_situations/{id}` | `payroll` | Updates a Family situation |
| `client.payroll.policyPeriods.changeStatus` | `api.payroll.policy_period.change_status` | POST | `/api/2027-01-01/resources/payroll/policy_periods/change_status` | `payroll` | Change statuses a Policy period |
| `client.payroll.supplements.list()` | `api.payroll.supplement.list(policy_period_ids:)` | GET | `/api/2027-01-01/resources/payroll/supplements` | `payroll_supplements` | Reads all Supplements |
| `client.payroll.supplements.create({ body })` | `api.payroll.supplement.create` | POST | `/api/2027-01-01/resources/payroll/supplements` | `payroll_supplements` | Creates a Supplement |
| `client.payroll.supplements.delete({ path: { id } })` | `api.payroll.supplement.delete(id:)` | DELETE | `/api/2027-01-01/resources/payroll/supplements/{id}` | `payroll_supplements` | Deletes a Supplement |
| `client.payroll.supplements.get({ path: { id } })` | `api.payroll.supplement.get(id:)` | GET | `/api/2027-01-01/resources/payroll/supplements/{id}` | `payroll_supplements` | Reads a single Supplement |
| `client.payroll.supplements.update({ path: { id }, body })` | `api.payroll.supplement.update(id:)` | PUT | `/api/2027-01-01/resources/payroll/supplements/{id}` | `payroll_supplements` | Updates a Supplement |

## payroll_employees

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.payrollEmployees.germanEmployeeData.list()` | `api.payroll_employees.german_employee_datum.list` | GET | `/api/2027-01-01/resources/payroll_employees/german_employee_data` | `payroll` | Reads all German employee data |
| `client.payrollEmployees.germanEmployeeData.create({ body })` | `api.payroll_employees.german_employee_datum.create` | POST | `/api/2027-01-01/resources/payroll_employees/german_employee_data` | `payroll` | Creates a German employee datum |
| `client.payrollEmployees.germanEmployeeData.get({ path: { id } })` | `api.payroll_employees.german_employee_datum.get(id:)` | GET | `/api/2027-01-01/resources/payroll_employees/german_employee_data/{id}` | `payroll` | Reads a single German employee datum |
| `client.payrollEmployees.germanEmployeeData.update({ path: { id }, body })` | `api.payroll_employees.german_employee_datum.update(id:)` | PUT | `/api/2027-01-01/resources/payroll_employees/german_employee_data/{id}` | `payroll` | Updates a German employee datum |
| `client.payrollEmployees.identifiers.list()` | `api.payroll_employees.identifier.list(country:)` | GET | `/api/2027-01-01/resources/payroll_employees/identifiers` | `payroll` | Reads all Identifiers |
| `client.payrollEmployees.identifiers.create({ body })` | `api.payroll_employees.identifier.create` | POST | `/api/2027-01-01/resources/payroll_employees/identifiers` | `payroll` | Creates an Identifier |
| `client.payrollEmployees.identifiers.delete({ path: { id } })` | `api.payroll_employees.identifier.delete(id:)` | DELETE | `/api/2027-01-01/resources/payroll_employees/identifiers/{id}` | `payroll` | Deletes an Identifier |
| `client.payrollEmployees.identifiers.get({ path: { id } })` | `api.payroll_employees.identifier.get(id:)` | GET | `/api/2027-01-01/resources/payroll_employees/identifiers/{id}` | `payroll` | Reads a single Identifier |
| `client.payrollEmployees.identifiers.update({ path: { id }, body })` | `api.payroll_employees.identifier.update(id:)` | PUT | `/api/2027-01-01/resources/payroll_employees/identifiers/{id}` | `payroll` | Updates an Identifier |

## payroll_integrations_base

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.payrollIntegrationsBase.codes.list()` | `api.payroll_integrations_base.code.list(integrations:)` | GET | `/api/2027-01-01/resources/payroll_integrations_base/codes` | `integrations` | Reads all Codes |
| `client.payrollIntegrationsBase.codes.create({ body })` | `api.payroll_integrations_base.code.create` | POST | `/api/2027-01-01/resources/payroll_integrations_base/codes` | `integrations` | Creates a Code |
| `client.payrollIntegrationsBase.codes.delete({ path: { id } })` | `api.payroll_integrations_base.code.delete(id:)` | DELETE | `/api/2027-01-01/resources/payroll_integrations_base/codes/{id}` | `integrations` | Deletes a Code |
| `client.payrollIntegrationsBase.codes.update({ path: { id }, body })` | `api.payroll_integrations_base.code.update(id:)` | PUT | `/api/2027-01-01/resources/payroll_integrations_base/codes/{id}` | `integrations` | Updates a Code |

## performance

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.performance.agreements.list()` | `api.performance.agreement.list` | GET | `/api/2027-01-01/resources/performance/agreements` | `performance` | Reads all Agreements |
| `client.performance.agreements.bulkInitiate` | `api.performance.agreement.bulk_initiate` | POST | `/api/2027-01-01/resources/performance/agreements/bulk_initiate` | `performance` | Bulk initiates an Agreement |
| `client.performance.agreements.initiate` | `api.performance.agreement.initiate` | POST | `/api/2027-01-01/resources/performance/agreements/initiate` | `performance` | Initiates an Agreement |
| `client.performance.agreements.get({ path: { id } })` | `api.performance.agreement.get(id:)` | GET | `/api/2027-01-01/resources/performance/agreements/{id}` | `performance` | Reads a single Agreement |
| `client.performance.companyEmployeeScoreScales.list()` | `api.performance.company_employee_score_scale.list` | GET | `/api/2027-01-01/resources/performance/company_employee_score_scales` | `performance` | Reads all Company employee score scales |
| `client.performance.companyEmployeeScoreScales.set` | `api.performance.company_employee_score_scale.set` | POST | `/api/2027-01-01/resources/performance/company_employee_score_scales/set` | `performance` | Sets a Company employee score scale |
| `client.performance.companyEmployeeScoreScales.get({ path: { id } })` | `api.performance.company_employee_score_scale.get(id:)` | GET | `/api/2027-01-01/resources/performance/company_employee_score_scales/{id}` | `performance` | Reads a single Company employee score scale |
| `client.performance.employeeScoreScales.list()` | `api.performance.employee_score_scale.list` | GET | `/api/2027-01-01/resources/performance/employee_score_scales` | `performance` | Reads all Employee score scales |
| `client.performance.employeeScoreScales.get({ path: { id } })` | `api.performance.employee_score_scale.get(id:)` | GET | `/api/2027-01-01/resources/performance/employee_score_scales/{id}` | `performance` | Reads a single Employee score scale |
| `client.performance.reviewEvaluationAnswers.list()` | `api.performance.review_evaluation_answer.list` | GET | `/api/2027-01-01/resources/performance/review_evaluation_answers` | `performance` | Reads all Review evaluation answers |
| `client.performance.reviewEvaluationScores.list()` | `api.performance.review_evaluation_score.list` | GET | `/api/2027-01-01/resources/performance/review_evaluation_scores` | `performance` | Reads all Review evaluation scores |
| `client.performance.reviewEvaluationScores.get({ path: { id } })` | `api.performance.review_evaluation_score.get(id:)` | GET | `/api/2027-01-01/resources/performance/review_evaluation_scores/{id}` | `performance` | Reads a single Review evaluation score |
| `client.performance.reviewEvaluations.list()` | `api.performance.review_evaluation.list` | GET | `/api/2027-01-01/resources/performance/review_evaluations` | `performance` | Reads all Review evaluations |
| `client.performance.reviewEvaluations.replaceReviewer` | `api.performance.review_evaluation.replace_reviewer` | POST | `/api/2027-01-01/resources/performance/review_evaluations/replace_reviewer` | `performance` | Replace reviewers a Review evaluation |
| `client.performance.reviewEvaluations.get({ path: { id } })` | `api.performance.review_evaluation.get(id:)` | GET | `/api/2027-01-01/resources/performance/review_evaluations/{id}` | `performance` | Reads a single Review evaluation |
| `client.performance.reviewOwners.list()` | `api.performance.review_owner.list` | GET | `/api/2027-01-01/resources/performance/review_owners` | `performance` | Reads all Review owners |
| `client.performance.reviewOwners.bulkCreate` | `api.performance.review_owner.bulk_create` | POST | `/api/2027-01-01/resources/performance/review_owners/bulk_create` | `performance` | Bulk creates a Review owner |
| `client.performance.reviewOwners.delete({ path: { id } })` | `api.performance.review_owner.delete(id:)` | DELETE | `/api/2027-01-01/resources/performance/review_owners/{id}` | `performance` | Deletes a Review owner |
| `client.performance.reviewProcessCustomTemplates.list()` | `api.performance.review_process_custom_template.list` | GET | `/api/2027-01-01/resources/performance/review_process_custom_templates` | API key only | Reads all Review process custom templates |
| `client.performance.reviewProcessCustomTemplates.get({ path: { id } })` | `api.performance.review_process_custom_template.get(id:)` | GET | `/api/2027-01-01/resources/performance/review_process_custom_templates/{id}` | API key only | Reads a single Review process custom template |
| `client.performance.reviewProcessEstimatedTargets.list()` | `api.performance.review_process_estimated_target.list` | GET | `/api/2027-01-01/resources/performance/review_process_estimated_targets` | `performance` | Reads all Review process estimated targets |
| `client.performance.reviewProcessTargets.list()` | `api.performance.review_process_target.list` | GET | `/api/2027-01-01/resources/performance/review_process_targets` | `performance` | Reads all Review process targets |
| `client.performance.reviewProcessTargets.addPeers` | `api.performance.review_process_target.add_peers` | POST | `/api/2027-01-01/resources/performance/review_process_targets/add_peers` | `performance` | Add peers a Review process target |
| `client.performance.reviewProcessTargets.bulkCreate` | `api.performance.review_process_target.bulk_create` | POST | `/api/2027-01-01/resources/performance/review_process_targets/bulk_create` | `performance` | Bulk creates a Review process target |
| `client.performance.reviewProcessTargets.removePeerEvaluations` | `api.performance.review_process_target.remove_peer_evaluations` | POST | `/api/2027-01-01/resources/performance/review_process_targets/remove_peer_evaluations` | `performance` | Remove peer evaluations a Review process target |
| `client.performance.reviewProcessTargets.delete({ path: { id } })` | `api.performance.review_process_target.delete(id:)` | DELETE | `/api/2027-01-01/resources/performance/review_process_targets/{id}` | `performance` | Deletes a Review process target |
| `client.performance.reviewProcessTargets.get({ path: { id } })` | `api.performance.review_process_target.get(id:)` | GET | `/api/2027-01-01/resources/performance/review_process_targets/{id}` | `performance` | Reads a single Review process target |
| `client.performance.reviewProcesses.list()` | `api.performance.review_process.list` | GET | `/api/2027-01-01/resources/performance/review_processes` | `performance` | Reads all Review processes |
| `client.performance.reviewProcesses.create({ body })` | `api.performance.review_process.create` | POST | `/api/2027-01-01/resources/performance/review_processes` | `performance` | Creates a Review process |
| `client.performance.reviewProcesses.createFromTemplate` | `api.performance.review_process.create_from_template` | POST | `/api/2027-01-01/resources/performance/review_processes/create_from_template` | API key only | Create from templates a Review process |
| `client.performance.reviewProcesses.duplicate` | `api.performance.review_process.duplicate` | POST | `/api/2027-01-01/resources/performance/review_processes/duplicate` | `performance` | Duplicates a Review process |
| `client.performance.reviewProcesses.remindInBulk` | `api.performance.review_process.remind_in_bulk` | POST | `/api/2027-01-01/resources/performance/review_processes/remind_in_bulk` | `performance` | Remind in bulks a Review process |
| `client.performance.reviewProcesses.removeSchedule` | `api.performance.review_process.remove_schedule` | POST | `/api/2027-01-01/resources/performance/review_processes/remove_schedule` | `performance` | Remove schedules a Review process |
| `client.performance.reviewProcesses.reopen` | `api.performance.review_process.reopen` | POST | `/api/2027-01-01/resources/performance/review_processes/reopen` | `performance` | Reopens a Review process |
| `client.performance.reviewProcesses.schedule` | `api.performance.review_process.schedule` | POST | `/api/2027-01-01/resources/performance/review_processes/schedule` | `performance` | Schedules a Review process |
| `client.performance.reviewProcesses.start` | `api.performance.review_process.start` | POST | `/api/2027-01-01/resources/performance/review_processes/start` | `performance` | Starts a Review process |
| `client.performance.reviewProcesses.stop` | `api.performance.review_process.stop` | POST | `/api/2027-01-01/resources/performance/review_processes/stop` | `performance` | Stops a Review process |
| `client.performance.reviewProcesses.toggleArchive` | `api.performance.review_process.toggle_archive` | POST | `/api/2027-01-01/resources/performance/review_processes/toggle_archive` | `performance` | Toggle archives a Review process |
| `client.performance.reviewProcesses.updateAgreementsConfiguration` | `api.performance.review_process.update_agreements_configuration` | POST | `/api/2027-01-01/resources/performance/review_processes/update_agreements_configuration` | `performance` | Update agreements configurations a Review process |
| `client.performance.reviewProcesses.updateBasicInfo` | `api.performance.review_process.update_basic_info` | POST | `/api/2027-01-01/resources/performance/review_processes/update_basic_info` | `performance` | Update basic infos a Review process |
| `client.performance.reviewProcesses.updateCompetenciesAssessmentsConfiguration` | `api.performance.review_process.update_competencies_assessments_configuration` | POST | `/api/2027-01-01/resources/performance/review_processes/update_competencies_assessments_configuration` | `performance` | Update competencies assessments configurations a Review process |
| `client.performance.reviewProcesses.updateDeadline` | `api.performance.review_process.update_deadline` | POST | `/api/2027-01-01/resources/performance/review_processes/update_deadline` | `performance` | Update deadlines a Review process |
| `client.performance.reviewProcesses.updateEmployeeScoreConfiguration` | `api.performance.review_process.update_employee_score_configuration` | POST | `/api/2027-01-01/resources/performance/review_processes/update_employee_score_configuration` | `performance` | Update employee score configurations a Review process |
| `client.performance.reviewProcesses.updateReviewerStrategies` | `api.performance.review_process.update_reviewer_strategies` | POST | `/api/2027-01-01/resources/performance/review_processes/update_reviewer_strategies` | `performance` | Update reviewer strategies a Review process |
| `client.performance.reviewProcesses.updateSchedule` | `api.performance.review_process.update_schedule` | POST | `/api/2027-01-01/resources/performance/review_processes/update_schedule` | `performance` | Update schedules a Review process |
| `client.performance.reviewProcesses.updateTargetStrategy` | `api.performance.review_process.update_target_strategy` | POST | `/api/2027-01-01/resources/performance/review_processes/update_target_strategy` | `performance` | Update target strategies a Review process |
| `client.performance.reviewProcesses.delete({ path: { id } })` | `api.performance.review_process.delete(id:)` | DELETE | `/api/2027-01-01/resources/performance/review_processes/{id}` | `performance` | Deletes a Review process |
| `client.performance.reviewProcesses.get({ path: { id } })` | `api.performance.review_process.get(id:)` | GET | `/api/2027-01-01/resources/performance/review_processes/{id}` | `performance` | Reads a single Review process |
| `client.performance.reviewQuestionnaireByStrategies.list()` | `api.performance.review_questionnaire_by_strategy.list` | GET | `/api/2027-01-01/resources/performance/review_questionnaire_by_strategies` | `performance` | Reads all Review questionnaire by strategies |
| `client.performance.reviewQuestionnaireByStrategies.updateDefaultRatingScale` | `api.performance.review_questionnaire_by_strategy.update_default_rating_scale` | POST | `/api/2027-01-01/resources/performance/review_questionnaire_by_strategies/update_default_rating_scale` | `performance` | Update default rating scales a Review questionnaire by strategy |
| `client.performance.reviewQuestionnaireByStrategies.updateQuestionnaireForStrategy` | `api.performance.review_questionnaire_by_strategy.update_questionnaire_for_strategy` | POST | `/api/2027-01-01/resources/performance/review_questionnaire_by_strategies/update_questionnaire_for_strategy` | `performance` | Update questionnaire for strategies a Review questionnaire by strategy |
| `client.performance.reviewQuestionnaireByStrategies.get({ path: { id } })` | `api.performance.review_questionnaire_by_strategy.get(id:)` | GET | `/api/2027-01-01/resources/performance/review_questionnaire_by_strategies/{id}` | `performance` | Reads a single Review questionnaire by strategy |
| `client.performance.reviewVisibilitySettings.list()` | `api.performance.review_visibility_setting.list` | GET | `/api/2027-01-01/resources/performance/review_visibility_settings` | `performance` | Reads all Review visibility settings |
| `client.performance.reviewVisibilitySettings.update({ path: { id }, body })` | `api.performance.review_visibility_setting.update(id:)` | PUT | `/api/2027-01-01/resources/performance/review_visibility_settings/{id}` | `performance` | Updates a Review visibility setting |
| `client.performance.targetManagers.list()` | `api.performance.target_manager.list(performance_review_process_ids:)` | GET | `/api/2027-01-01/resources/performance/target_managers` | `performance` | Reads all Target managers |
| `client.performance.targetManagers.get({ path: { id } })` | `api.performance.target_manager.get(id:)` | GET | `/api/2027-01-01/resources/performance/target_managers/{id}` | `performance` | Reads a single Target manager |

## posts

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.posts.comments.list()` | `api.posts.comment.list(post_ids:)` | GET | `/api/2027-01-01/resources/posts/comments` | `posts` | Reads all Comments |
| `client.posts.comments.create({ body })` | `api.posts.comment.create` | POST | `/api/2027-01-01/resources/posts/comments` | `posts` | Creates a Comment |
| `client.posts.comments.delete({ path: { id } })` | `api.posts.comment.delete(id:)` | DELETE | `/api/2027-01-01/resources/posts/comments/{id}` | `posts` | Deletes a Comment |
| `client.posts.comments.get({ path: { id } })` | `api.posts.comment.get(id:)` | GET | `/api/2027-01-01/resources/posts/comments/{id}` | `posts` | Reads a single Comment |
| `client.posts.comments.update({ path: { id }, body })` | `api.posts.comment.update(id:)` | PUT | `/api/2027-01-01/resources/posts/comments/{id}` | `posts` | Updates a Comment |
| `client.posts.groups.list()` | `api.posts.group.list` | GET | `/api/2027-01-01/resources/posts/groups` | `posts` | Reads all Groups |
| `client.posts.groups.create({ body })` | `api.posts.group.create` | POST | `/api/2027-01-01/resources/posts/groups` | `posts` | Creates a Group |
| `client.posts.groups.archive` | `api.posts.group.archive` | POST | `/api/2027-01-01/resources/posts/groups/archive` | `posts` | Archives a Group |
| `client.posts.groups.delete({ path: { id } })` | `api.posts.group.delete(id:)` | DELETE | `/api/2027-01-01/resources/posts/groups/{id}` | `posts` | Deletes a Group |
| `client.posts.groups.get({ path: { id } })` | `api.posts.group.get(id:)` | GET | `/api/2027-01-01/resources/posts/groups/{id}` | `posts` | Reads a single Group |
| `client.posts.groups.update({ path: { id }, body })` | `api.posts.group.update(id:)` | PUT | `/api/2027-01-01/resources/posts/groups/{id}` | `posts` | Updates a Group |
| `client.posts.posts.list()` | `api.posts.post.list` | GET | `/api/2027-01-01/resources/posts/posts` | `posts` | Reads all Posts |
| `client.posts.posts.create({ body })` | `api.posts.post.create` | POST | `/api/2027-01-01/resources/posts/posts` | `posts` | Creates a Post |
| `client.posts.posts.delete({ path: { id } })` | `api.posts.post.delete(id:)` | DELETE | `/api/2027-01-01/resources/posts/posts/{id}` | `posts` | Deletes a Post |
| `client.posts.posts.get({ path: { id } })` | `api.posts.post.get(id:)` | GET | `/api/2027-01-01/resources/posts/posts/{id}` | `posts` | Reads a single Post |
| `client.posts.posts.update({ path: { id }, body })` | `api.posts.post.update(id:)` | PUT | `/api/2027-01-01/resources/posts/posts/{id}` | `posts` | Updates a Post |

## processes

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.processes.materializedProcesses.create({ body })` | `api.processes.materialized_process.create` | POST | `/api/2027-01-01/resources/processes/materialized_processes` | `processes` | Creates a Materialized process |
| `client.processes.processes.list()` | `api.processes.process.list` | GET | `/api/2027-01-01/resources/processes/processes` | `processes` | Reads all Processes |
| `client.processes.processes.get({ path: { id } })` | `api.processes.process.get(id:)` | GET | `/api/2027-01-01/resources/processes/processes/{id}` | `processes` | Reads a single Process |

## procurement

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.procurement.poFieldValues.list()` | `api.procurement.po_field_value.list` | GET | `/api/2027-01-01/resources/procurement/po_field_values` | `finance` | Reads all Po field values |
| `client.procurement.poFieldValues.get({ path: { id } })` | `api.procurement.po_field_value.get(id:)` | GET | `/api/2027-01-01/resources/procurement/po_field_values/{id}` | `finance` | Reads a single Po field value |
| `client.procurement.poLineItems.list()` | `api.procurement.po_line_item.list` | GET | `/api/2027-01-01/resources/procurement/po_line_items` | `finance` | Reads all Po line items |
| `client.procurement.poLineItems.get({ path: { id } })` | `api.procurement.po_line_item.get(id:)` | GET | `/api/2027-01-01/resources/procurement/po_line_items/{id}` | `finance` | Reads a single Po line item |
| `client.procurement.poTemplateFieldDefinitions.list()` | `api.procurement.po_template_field_definition.list` | GET | `/api/2027-01-01/resources/procurement/po_template_field_definitions` | `finance` | Reads all Po template field definitions |
| `client.procurement.poTemplateFieldDefinitions.get({ path: { id } })` | `api.procurement.po_template_field_definition.get(id:)` | GET | `/api/2027-01-01/resources/procurement/po_template_field_definitions/{id}` | `finance` | Reads a single Po template field definition |
| `client.procurement.poTemplateVersions.list()` | `api.procurement.po_template_version.list` | GET | `/api/2027-01-01/resources/procurement/po_template_versions` | `finance` | Reads all Po template versions |
| `client.procurement.poTemplateVersions.get({ path: { id } })` | `api.procurement.po_template_version.get(id:)` | GET | `/api/2027-01-01/resources/procurement/po_template_versions/{id}` | `finance` | Reads a single Po template version |
| `client.procurement.poTemplates.list()` | `api.procurement.po_template.list` | GET | `/api/2027-01-01/resources/procurement/po_templates` | `finance` | Reads all Po templates |
| `client.procurement.poTemplates.get({ path: { id } })` | `api.procurement.po_template.get(id:)` | GET | `/api/2027-01-01/resources/procurement/po_templates/{id}` | `finance` | Reads a single Po template |
| `client.procurement.purchaseOrders.list()` | `api.procurement.purchase_order.list` | GET | `/api/2027-01-01/resources/procurement/purchase_orders` | `finance` | Reads all Purchase orders |
| `client.procurement.purchaseOrders.create({ body })` | `api.procurement.purchase_order.create` | POST | `/api/2027-01-01/resources/procurement/purchase_orders` | `finance` | Creates a Purchase order |
| `client.procurement.purchaseOrders.get({ path: { id } })` | `api.procurement.purchase_order.get(id:)` | GET | `/api/2027-01-01/resources/procurement/purchase_orders/{id}` | `finance` | Reads a single Purchase order |
| `client.procurement.purchaseOrders.update({ path: { id }, body })` | `api.procurement.purchase_order.update(id:)` | PUT | `/api/2027-01-01/resources/procurement/purchase_orders/{id}` | `finance` | Updates a Purchase order |
| `client.procurement.purchaseRequests.list()` | `api.procurement.purchase_request.list` | GET | `/api/2027-01-01/resources/procurement/purchase_requests` | `finance` | Reads all Purchase requests |
| `client.procurement.purchaseRequests.get({ path: { id } })` | `api.procurement.purchase_request.get(id:)` | GET | `/api/2027-01-01/resources/procurement/purchase_requests/{id}` | `finance` | Reads a single Purchase request |
| `client.procurement.types.list()` | `api.procurement.type.list` | GET | `/api/2027-01-01/resources/procurement/types` | `finance` | Reads all Types |
| `client.procurement.types.get({ path: { id } })` | `api.procurement.type.get(id:)` | GET | `/api/2027-01-01/resources/procurement/types/{id}` | `finance` | Reads a single Type |

## project_management

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.projectManagement.budgetStrategies.list()` | `api.project_management.budget_strategy.list` | GET | `/api/2027-01-01/resources/project_management/budget_strategies` | API key only | Reads all Budget strategies |
| `client.projectManagement.budgetStrategies.create({ body })` | `api.project_management.budget_strategy.create` | POST | `/api/2027-01-01/resources/project_management/budget_strategies` | API key only | Creates a Budget strategy |
| `client.projectManagement.budgetStrategies.delete({ path: { id } })` | `api.project_management.budget_strategy.delete(id:)` | DELETE | `/api/2027-01-01/resources/project_management/budget_strategies/{id}` | API key only | Deletes a Budget strategy |
| `client.projectManagement.budgetStrategies.get({ path: { id } })` | `api.project_management.budget_strategy.get(id:)` | GET | `/api/2027-01-01/resources/project_management/budget_strategies/{id}` | API key only | Reads a single Budget strategy |
| `client.projectManagement.budgetStrategies.update({ path: { id }, body })` | `api.project_management.budget_strategy.update(id:)` | PUT | `/api/2027-01-01/resources/project_management/budget_strategies/{id}` | API key only | Updates a Budget strategy |
| `client.projectManagement.expenseRecords.list()` | `api.project_management.expense_record.list` | GET | `/api/2027-01-01/resources/project_management/expense_records` | `project_management_expenses` | Reads all Expense records |
| `client.projectManagement.expenseRecords.get({ path: { id } })` | `api.project_management.expense_record.get(id:)` | GET | `/api/2027-01-01/resources/project_management/expense_records/{id}` | `project_management_expenses` | Reads a single Expense record |
| `client.projectManagement.exportableExpenses.list()` | `api.project_management.exportable_expense.list(start_date:, end_date:, project_ids:)` | GET | `/api/2027-01-01/resources/project_management/exportable_expenses` | `project_management_expenses` | Reads all Exportable expenses |
| `client.projectManagement.imputableProjects.list()` | `api.project_management.imputable_project.list` | GET | `/api/2027-01-01/resources/project_management/imputable_projects` | `project_management_projects` | Reads all Imputable projects |
| `client.projectManagement.imputableProjects.get({ path: { id } })` | `api.project_management.imputable_project.get(id:)` | GET | `/api/2027-01-01/resources/project_management/imputable_projects/{id}` | `project_management_projects` | Reads a single Imputable project |
| `client.projectManagement.plannedRecords.list()` | `api.project_management.planned_record.list` | GET | `/api/2027-01-01/resources/project_management/planned_records` | `project_management_projects` | Reads all Planned records |
| `client.projectManagement.plannedRecords.bulkCreate` | `api.project_management.planned_record.bulk_create` | POST | `/api/2027-01-01/resources/project_management/planned_records/bulk_create` | `project_management_projects` | Bulk creates a Planned record |
| `client.projectManagement.plannedRecords.delete({ path: { id } })` | `api.project_management.planned_record.delete(id:)` | DELETE | `/api/2027-01-01/resources/project_management/planned_records/{id}` | `project_management_projects` | Deletes a Planned record |
| `client.projectManagement.plannedRecords.get({ path: { id } })` | `api.project_management.planned_record.get(id:)` | GET | `/api/2027-01-01/resources/project_management/planned_records/{id}` | `project_management_projects` | Reads a single Planned record |
| `client.projectManagement.plannedRecords.update({ path: { id }, body })` | `api.project_management.planned_record.update(id:)` | PUT | `/api/2027-01-01/resources/project_management/planned_records/{id}` | `project_management_projects` | Updates a Planned record |
| `client.projectManagement.projectRoles.list()` | — | GET | `/api/2027-01-01/resources/project_management/project_roles` | `project_management_projects` | Reads all Project roles |
| `client.projectManagement.projectRoles.bulkAssign` | — | POST | `/api/2027-01-01/resources/project_management/project_roles/bulk_assign` | `project_management_projects` | Bulk assigns a Project role |
| `client.projectManagement.projectRoles.unassign` | — | POST | `/api/2027-01-01/resources/project_management/project_roles/unassign` | `project_management_projects` | Unassigns a Project role |
| `client.projectManagement.projectRoles.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/project_management/project_roles/{id}` | `project_management_projects` | Reads a single Project role |
| `client.projectManagement.projectRoles.update({ path: { id }, body })` | — | PUT | `/api/2027-01-01/resources/project_management/project_roles/{id}` | `project_management_projects` | Updates a Project role |
| `client.projectManagement.projectTaskComments.list()` | — | GET | `/api/2027-01-01/resources/project_management/project_task_comments` | `project_management_projects` | Reads all Project task comments |
| `client.projectManagement.projectTaskComments.create({ body })` | — | POST | `/api/2027-01-01/resources/project_management/project_task_comments` | `project_management_projects` | Creates a Project task comment |
| `client.projectManagement.projectTaskComments.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/project_management/project_task_comments/{id}` | `project_management_projects` | Reads a single Project task comment |
| `client.projectManagement.projectTasks.list()` | `api.project_management.project_task.list(ids:, project_ids:, subproject_ids:, completed:, overdue:, search:, due_status:, client_ids:)` | GET | `/api/2027-01-01/resources/project_management/project_tasks` | `project_management_projects` | Reads all Project tasks |
| `client.projectManagement.projectTasks.create({ body })` | `api.project_management.project_task.create(name:, project_id:, status:)` | POST | `/api/2027-01-01/resources/project_management/project_tasks` | `project_management_projects` | Creates a Project task |
| `client.projectManagement.projectTasks.bulkDestroy` | `api.project_management.project_task.bulk_destroy` | POST | `/api/2027-01-01/resources/project_management/project_tasks/bulk_destroy` | `project_management_projects` | Bulk destroys a Project task |
| `client.projectManagement.projectTasks.bulkDuplicate` | `api.project_management.project_task.bulk_duplicate` | POST | `/api/2027-01-01/resources/project_management/project_tasks/bulk_duplicate` | `project_management_projects` | Bulk duplicates a Project task |
| `client.projectManagement.projectTasks.get({ path: { id } })` | `api.project_management.project_task.get(id:)` | GET | `/api/2027-01-01/resources/project_management/project_tasks/{id}` | `project_management_projects` | Reads a single Project task |
| `client.projectManagement.projectTasks.update({ path: { id }, body })` | `api.project_management.project_task.update(id:, id2:, name:, project_id:)` | PUT | `/api/2027-01-01/resources/project_management/project_tasks/{id}` | `project_management_projects` | Updates a Project task |
| `client.projectManagement.projectWorkers.list()` | `api.project_management.project_worker.list` | GET | `/api/2027-01-01/resources/project_management/project_workers` | `project_management_projects` | Reads all Project workers |
| `client.projectManagement.projectWorkers.create({ body })` | `api.project_management.project_worker.create` | POST | `/api/2027-01-01/resources/project_management/project_workers` | `project_management_projects` | Creates a Project worker |
| `client.projectManagement.projectWorkers.bulkAssign` | `api.project_management.project_worker.bulk_assign` | POST | `/api/2027-01-01/resources/project_management/project_workers/bulk_assign` | `project_management_projects` | Bulk assigns a Project worker |
| `client.projectManagement.projectWorkers.bulkCreate` | `api.project_management.project_worker.bulk_create` | POST | `/api/2027-01-01/resources/project_management/project_workers/bulk_create` | `project_management_projects` | Bulk creates a Project worker |
| `client.projectManagement.projectWorkers.unassign` | `api.project_management.project_worker.unassign` | POST | `/api/2027-01-01/resources/project_management/project_workers/unassign` | `project_management_projects` | Unassigns a Project worker |
| `client.projectManagement.projectWorkers.get({ path: { id } })` | `api.project_management.project_worker.get(id:)` | GET | `/api/2027-01-01/resources/project_management/project_workers/{id}` | `project_management_projects` | Reads a single Project worker |
| `client.projectManagement.projects.list()` | `api.project_management.project.list(include_inputed_minutes:)` | GET | `/api/2027-01-01/resources/project_management/projects` | `project_management_projects` | Reads all Projects |
| `client.projectManagement.projects.create({ body })` | `api.project_management.project.create` | POST | `/api/2027-01-01/resources/project_management/projects` | `project_management_projects` | Creates a Project |
| `client.projectManagement.projects.activate` | `api.project_management.project.activate` | POST | `/api/2027-01-01/resources/project_management/projects/activate` | `project_management_projects` | Activates a Project |
| `client.projectManagement.projects.changeAssignment` | `api.project_management.project.change_assignment` | POST | `/api/2027-01-01/resources/project_management/projects/change_assignment` | `project_management_projects` | Change assignments a Project |
| `client.projectManagement.projects.changeStatus` | `api.project_management.project.change_status` | POST | `/api/2027-01-01/resources/project_management/projects/change_status` | `project_management_projects` | Change statuses a Project |
| `client.projectManagement.projects.close` | `api.project_management.project.close` | POST | `/api/2027-01-01/resources/project_management/projects/close` | `project_management_projects` | Closes a Project |
| `client.projectManagement.projects.softDelete` | `api.project_management.project.soft_delete` | POST | `/api/2027-01-01/resources/project_management/projects/soft_delete` | `project_management_projects` | Soft deletes a Project |
| `client.projectManagement.projects.get({ path: { id } })` | `api.project_management.project.get(id:)` | GET | `/api/2027-01-01/resources/project_management/projects/{id}` | `project_management_projects` | Reads a single Project |
| `client.projectManagement.projects.update({ path: { id }, body })` | `api.project_management.project.update(id:)` | PUT | `/api/2027-01-01/resources/project_management/projects/{id}` | `project_management_projects` | Updates a Project |
| `client.projectManagement.rates.list()` | `api.project_management.rate.list` | GET | `/api/2027-01-01/resources/project_management/rates` | `project_management_projects` | Reads all Rates |
| `client.projectManagement.rates.get({ path: { id } })` | `api.project_management.rate.get(id:)` | GET | `/api/2027-01-01/resources/project_management/rates/{id}` | `project_management_projects` | Reads a single Rate |
| `client.projectManagement.subprojectWorkers.list()` | — | GET | `/api/2027-01-01/resources/project_management/subproject_workers` | `project_management_projects` | Reads all Subproject workers |
| `client.projectManagement.subprojectWorkers.create({ body })` | — | POST | `/api/2027-01-01/resources/project_management/subproject_workers` | `project_management_projects` | Creates a Subproject worker |
| `client.projectManagement.subprojectWorkers.bulkAssign` | — | POST | `/api/2027-01-01/resources/project_management/subproject_workers/bulk_assign` | `project_management_projects` | Bulk assigns a Subproject worker |
| `client.projectManagement.subprojectWorkers.unassign` | — | POST | `/api/2027-01-01/resources/project_management/subproject_workers/unassign` | `project_management_projects` | Unassigns a Subproject worker |
| `client.projectManagement.subprojectWorkers.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/project_management/subproject_workers/{id}` | `project_management_projects` | Reads a single Subproject worker |
| `client.projectManagement.subprojects.list()` | `api.project_management.subproject.list` | GET | `/api/2027-01-01/resources/project_management/subprojects` | `project_management_projects` | Reads all Subprojects |
| `client.projectManagement.subprojects.create({ body })` | `api.project_management.subproject.create` | POST | `/api/2027-01-01/resources/project_management/subprojects` | `project_management_projects` | Creates a Subproject |
| `client.projectManagement.subprojects.rename` | `api.project_management.subproject.rename` | POST | `/api/2027-01-01/resources/project_management/subprojects/rename` | `project_management_projects` | Renames a Subproject |
| `client.projectManagement.subprojects.delete({ path: { id } })` | `api.project_management.subproject.delete(id:)` | DELETE | `/api/2027-01-01/resources/project_management/subprojects/{id}` | `project_management_projects` | Deletes a Subproject |
| `client.projectManagement.subprojects.get({ path: { id } })` | `api.project_management.subproject.get(id:)` | GET | `/api/2027-01-01/resources/project_management/subprojects/{id}` | `project_management_projects` | Reads a single Subproject |
| `client.projectManagement.subprojects.update({ path: { id }, body })` | `api.project_management.subproject.update(id:)` | PUT | `/api/2027-01-01/resources/project_management/subprojects/{id}` | `project_management_projects` | Updates a Subproject |
| `client.projectManagement.timeRecords.list()` | `api.project_management.time_record.list` | GET | `/api/2027-01-01/resources/project_management/time_records` | `project_management_time` | Reads all Time records |
| `client.projectManagement.timeRecords.create({ body })` | `api.project_management.time_record.create` | POST | `/api/2027-01-01/resources/project_management/time_records` | `project_management_time` | Creates a Time record |
| `client.projectManagement.timeRecords.bulkDelete` | `api.project_management.time_record.bulk_delete` | POST | `/api/2027-01-01/resources/project_management/time_records/bulk_delete` | `project_management_time` | Bulk deletes a Time record |
| `client.projectManagement.timeRecords.bulkProcess` | `api.project_management.time_record.bulk_process` | POST | `/api/2027-01-01/resources/project_management/time_records/bulk_process` | `project_management_time` | Bulk processes a Time record |
| `client.projectManagement.timeRecords.updateObservations` | `api.project_management.time_record.update_observations` | POST | `/api/2027-01-01/resources/project_management/time_records/update_observations` | `project_management_time` | Update observations a Time record |
| `client.projectManagement.timeRecords.updateProjectWorker` | `api.project_management.time_record.update_project_worker` | POST | `/api/2027-01-01/resources/project_management/time_records/update_project_worker` | `project_management_time` | Update project workers a Time record |
| `client.projectManagement.timeRecords.delete({ path: { id } })` | `api.project_management.time_record.delete(id:)` | DELETE | `/api/2027-01-01/resources/project_management/time_records/{id}` | `project_management_time` | Deletes a Time record |
| `client.projectManagement.timeRecords.get({ path: { id } })` | `api.project_management.time_record.get(id:)` | GET | `/api/2027-01-01/resources/project_management/time_records/{id}` | `project_management_time` | Reads a single Time record |

## shift_management

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.shiftManagement.shifts.list()` | `api.shift_management.shift.list` | GET | `/api/2027-01-01/resources/shift_management/shifts` | `shift_management` | Reads all Shifts |
| `client.shiftManagement.shifts.create({ body })` | `api.shift_management.shift.create` | POST | `/api/2027-01-01/resources/shift_management/shifts` | `shift_management` | Creates a Shift |
| `client.shiftManagement.shifts.bulkCreate` | `api.shift_management.shift.bulk_create` | POST | `/api/2027-01-01/resources/shift_management/shifts/bulk_create` | `shift_management` | Bulk creates a Shift |
| `client.shiftManagement.shifts.bulkDelete` | `api.shift_management.shift.bulk_delete` | POST | `/api/2027-01-01/resources/shift_management/shifts/bulk_delete` | `shift_management` | Bulk deletes a Shift |
| `client.shiftManagement.shifts.publish` | — | POST | `/api/2027-01-01/resources/shift_management/shifts/publish` | `shift_management` | Publishes draft shifts |
| `client.shiftManagement.shifts.delete({ path: { id } })` | `api.shift_management.shift.delete(id:)` | DELETE | `/api/2027-01-01/resources/shift_management/shifts/{id}` | `shift_management` | Deletes a Shift |
| `client.shiftManagement.shifts.get({ path: { id } })` | `api.shift_management.shift.get(id:)` | GET | `/api/2027-01-01/resources/shift_management/shifts/{id}` | `shift_management` | Reads a single Shift |

## tasks

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.tasks.taskFiles.list()` | `api.tasks.task_file.list(task_id:)` | GET | `/api/2027-01-01/resources/tasks/task_files` | `tasks` | Reads all Task files |
| `client.tasks.taskFiles.create({ body })` | `api.tasks.task_file.create(task_id:, file:)` | POST | `/api/2027-01-01/resources/tasks/task_files` | `tasks` | Creates a Task file |
| `client.tasks.taskFiles.delete({ path: { id } })` | `api.tasks.task_file.delete(id:)` | DELETE | `/api/2027-01-01/resources/tasks/task_files/{id}` | `tasks` | Deletes a Task file |
| `client.tasks.taskFiles.get({ path: { id } })` | `api.tasks.task_file.get(id:)` | GET | `/api/2027-01-01/resources/tasks/task_files/{id}` | `tasks` | Reads a single Task file |
| `client.tasks.tasks.list()` | `api.tasks.task.list` | GET | `/api/2027-01-01/resources/tasks/tasks` | `tasks` | Reads all Tasks |
| `client.tasks.tasks.create({ body })` | `api.tasks.task.create` | POST | `/api/2027-01-01/resources/tasks/tasks` | `tasks` | Creates a Task |
| `client.tasks.tasks.bulkCreate` | `api.tasks.task.bulk_create` | POST | `/api/2027-01-01/resources/tasks/tasks/bulk_create` | `tasks` | Bulk creates a Task |
| `client.tasks.tasks.bulkDelete` | `api.tasks.task.bulk_delete` | POST | `/api/2027-01-01/resources/tasks/tasks/bulk_delete` | `tasks` | Bulk deletes a Task |
| `client.tasks.tasks.bulkUpdate` | `api.tasks.task.bulk_update` | POST | `/api/2027-01-01/resources/tasks/tasks/bulk_update` | `tasks` | Bulk updates a Task |
| `client.tasks.tasks.copy` | `api.tasks.task.copy` | POST | `/api/2027-01-01/resources/tasks/tasks/copy` | `tasks` | Copies a Task |
| `client.tasks.tasks.createComment` | `api.tasks.task.create_comment` | POST | `/api/2027-01-01/resources/tasks/tasks/create_comment` | `tasks` | Create comments a Task |
| `client.tasks.tasks.delete({ path: { id } })` | `api.tasks.task.delete(id:)` | DELETE | `/api/2027-01-01/resources/tasks/tasks/{id}` | `tasks` | Deletes a Task |
| `client.tasks.tasks.get({ path: { id } })` | `api.tasks.task.get(id:)` | GET | `/api/2027-01-01/resources/tasks/tasks/{id}` | `tasks` | Reads a single Task |
| `client.tasks.tasks.update({ path: { id }, body })` | `api.tasks.task.update(id:)` | PUT | `/api/2027-01-01/resources/tasks/tasks/{id}` | `tasks` | Updates a Task |

## teams

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.teams.memberships.list()` | `api.teams.membership.list` | GET | `/api/2027-01-01/resources/teams/memberships` | `employees` | Reads all Memberships |
| `client.teams.memberships.create({ body })` | `api.teams.membership.create` | POST | `/api/2027-01-01/resources/teams/memberships` | `employees` | Creates a Membership |
| `client.teams.memberships.move` | `api.teams.membership.move` | POST | `/api/2027-01-01/resources/teams/memberships/move` | `employees` | Moves a Membership |
| `client.teams.memberships.delete({ path: { id } })` | `api.teams.membership.delete(id:)` | DELETE | `/api/2027-01-01/resources/teams/memberships/{id}` | `employees` | Deletes a Membership |
| `client.teams.memberships.get({ path: { id } })` | `api.teams.membership.get(id:)` | GET | `/api/2027-01-01/resources/teams/memberships/{id}` | `employees` | Reads a single Membership |
| `client.teams.memberships.update({ path: { id }, body })` | `api.teams.membership.update(id:)` | PUT | `/api/2027-01-01/resources/teams/memberships/{id}` | `employees` | Updates a Membership |
| `client.teams.teams.list()` | `api.teams.team.list` | GET | `/api/2027-01-01/resources/teams/teams` | `employees` | Reads all Teams |
| `client.teams.teams.create({ body })` | `api.teams.team.create` | POST | `/api/2027-01-01/resources/teams/teams` | `employees` | Creates a Team |
| `client.teams.teams.move` | `api.teams.team.move` | POST | `/api/2027-01-01/resources/teams/teams/move` | `employees` | Moves a Team |
| `client.teams.teams.delete({ path: { id } })` | `api.teams.team.delete(id:)` | DELETE | `/api/2027-01-01/resources/teams/teams/{id}` | `employees` | Deletes a Team |
| `client.teams.teams.get({ path: { id } })` | `api.teams.team.get(id:)` | GET | `/api/2027-01-01/resources/teams/teams/{id}` | `employees` | Reads a single Team |
| `client.teams.teams.update({ path: { id }, body })` | `api.teams.team.update(id:)` | PUT | `/api/2027-01-01/resources/teams/teams/{id}` | `employees` | Updates a Team |

## time_planning

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.timePlanning.plannedBreaks.list()` | `api.time_planning.planned_break.list(ids:, paid:, default_shift_ids:, shift_ids:, day_configuration_ids:, shift_configuration_ids:, active_break_configuration:)` | GET | `/api/2027-01-01/resources/time_planning/planned_breaks` | `shift_management` or `time_tracking` | Reads all Planned breaks |
| `client.timePlanning.plannedBreaks.bulkCreate` | `api.time_planning.planned_break.bulk_create` | POST | `/api/2027-01-01/resources/time_planning/planned_breaks/bulk_create` | `shift_management` or `time_tracking` | Bulk creates a Planned break |
| `client.timePlanning.plannedBreaks.get({ path: { id } })` | `api.time_planning.planned_break.get(id:)` | GET | `/api/2027-01-01/resources/time_planning/planned_breaks/{id}` | `shift_management` or `time_tracking` | Reads a single Planned break |
| `client.timePlanning.planningVersions.list()` | `api.time_planning.planning_version.list(only_active:)` | GET | `/api/2027-01-01/resources/time_planning/planning_versions` | `time_tracking` | Reads all Planning versions |
| `client.timePlanning.planningVersions.create({ body })` | `api.time_planning.planning_version.create` | POST | `/api/2027-01-01/resources/time_planning/planning_versions` | `time_tracking` | Creates a Planning version |
| `client.timePlanning.planningVersions.bulkCreate` | `api.time_planning.planning_version.bulk_create` | POST | `/api/2027-01-01/resources/time_planning/planning_versions/bulk_create` | `time_tracking` | Bulk creates a Planning version |
| `client.timePlanning.planningVersions.delete({ path: { id } })` | `api.time_planning.planning_version.delete(id:)` | DELETE | `/api/2027-01-01/resources/time_planning/planning_versions/{id}` | `time_tracking` | Deletes a Planning version |
| `client.timePlanning.planningVersions.update({ path: { id }, body })` | `api.time_planning.planning_version.update(id:)` | PUT | `/api/2027-01-01/resources/time_planning/planning_versions/{id}` | `time_tracking` | Updates a Planning version |

## time_settings

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.timeSettings.breakConfigurations.list()` | `api.time_settings.break_configuration.list(active:)` | GET | `/api/2027-01-01/resources/time_settings/break_configurations` | `time_tracking` | Reads all Break configurations |
| `client.timeSettings.breakConfigurations.create({ body })` | `api.time_settings.break_configuration.create` | POST | `/api/2027-01-01/resources/time_settings/break_configurations` | `time_tracking` | Creates a Break configuration |
| `client.timeSettings.breakConfigurations.get({ path: { id } })` | `api.time_settings.break_configuration.get(id:)` | GET | `/api/2027-01-01/resources/time_settings/break_configurations/{id}` | `time_tracking` | Reads a single Break configuration |
| `client.timeSettings.breakConfigurations.update({ path: { id }, body })` | `api.time_settings.break_configuration.update(id:)` | PUT | `/api/2027-01-01/resources/time_settings/break_configurations/{id}` | `time_tracking` | Updates a Break configuration |
| `client.timeSettings.splitCustomTimeRangeCategories.list()` | `api.time_settings.split_custom_time_range_category.list` | GET | `/api/2027-01-01/resources/time_settings/split_custom_time_range_categories` | `time_tracking` | Reads all Split custom time range categories |
| `client.timeSettings.splitCustomTimeRangeCategories.get({ path: { id } })` | `api.time_settings.split_custom_time_range_category.get(id:)` | GET | `/api/2027-01-01/resources/time_settings/split_custom_time_range_categories/{id}` | `time_tracking` | Reads a single Split custom time range category |

## timeoff

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.timeoff.allowanceIncidences.list()` | `api.timeoff.allowance_incidence.list` | GET | `/api/2027-01-01/resources/timeoff/allowance_incidences` | `time_off` | Reads all Allowance incidences |
| `client.timeoff.allowanceIncidences.create({ body })` | `api.timeoff.allowance_incidence.create` | POST | `/api/2027-01-01/resources/timeoff/allowance_incidences` | `time_off` | Creates an Allowance incidence |
| `client.timeoff.allowanceIncidences.bulkCreate` | — | POST | `/api/2027-01-01/resources/timeoff/allowance_incidences/bulk_create` | `time_off` | Bulk creates an Allowance incidence |
| `client.timeoff.allowanceIncidences.bulkDelete` | — | POST | `/api/2027-01-01/resources/timeoff/allowance_incidences/bulk_delete` | `time_off` | Bulk deletes an Allowance incidence |
| `client.timeoff.allowanceIncidences.bulkUpdate` | — | POST | `/api/2027-01-01/resources/timeoff/allowance_incidences/bulk_update` | `time_off` | Bulk updates an Allowance incidence |
| `client.timeoff.allowanceIncidences.delete({ path: { id } })` | `api.timeoff.allowance_incidence.delete(id:)` | DELETE | `/api/2027-01-01/resources/timeoff/allowance_incidences/{id}` | `time_off` | Deletes an Allowance incidence |
| `client.timeoff.allowanceIncidences.get({ path: { id } })` | `api.timeoff.allowance_incidence.get(id:)` | GET | `/api/2027-01-01/resources/timeoff/allowance_incidences/{id}` | `time_off` | Reads a single Allowance incidence |
| `client.timeoff.allowanceIncidences.update({ path: { id }, body })` | `api.timeoff.allowance_incidence.update(id:)` | PUT | `/api/2027-01-01/resources/timeoff/allowance_incidences/{id}` | `time_off` | Updates an Allowance incidence |
| `client.timeoff.allowanceStats.list()` | `api.timeoff.allowance_stat.list` | GET | `/api/2027-01-01/resources/timeoff/allowance_stats` | `time_off` | Reads all Allowance stats |
| `client.timeoff.allowanceStats.get({ path: { id } })` | `api.timeoff.allowance_stat.get(id:)` | GET | `/api/2027-01-01/resources/timeoff/allowance_stats/{id}` | `time_off` | Reads a single Allowance stat |
| `client.timeoff.allowances.list()` | `api.timeoff.allowance.list` | GET | `/api/2027-01-01/resources/timeoff/allowances` | `time_off` | Reads all Allowances |
| `client.timeoff.allowances.create({ body })` | `api.timeoff.allowance.create` | POST | `/api/2027-01-01/resources/timeoff/allowances` | `time_off` | Creates an Allowance |
| `client.timeoff.allowances.deleteWithAltAllowance` | `api.timeoff.allowance.delete_with_alt_allowance` | POST | `/api/2027-01-01/resources/timeoff/allowances/delete_with_alt_allowance` | `time_off` | Delete with alt allowances an Allowance |
| `client.timeoff.allowances.delete({ path: { id } })` | `api.timeoff.allowance.delete(id:)` | DELETE | `/api/2027-01-01/resources/timeoff/allowances/{id}` | `time_off` | Deletes an Allowance |
| `client.timeoff.allowances.get({ path: { id } })` | `api.timeoff.allowance.get(id:)` | GET | `/api/2027-01-01/resources/timeoff/allowances/{id}` | `time_off` | Reads a single Allowance |
| `client.timeoff.allowances.update({ path: { id }, body })` | `api.timeoff.allowance.update(id:)` | PUT | `/api/2027-01-01/resources/timeoff/allowances/{id}` | `time_off` | Updates an Allowance |
| `client.timeoff.blockedPeriods.list()` | `api.timeoff.blocked_period.list` | GET | `/api/2027-01-01/resources/timeoff/blocked_periods` | `time_off` | Reads all Blocked periods |
| `client.timeoff.blockedPeriods.create({ body })` | `api.timeoff.blocked_period.create` | POST | `/api/2027-01-01/resources/timeoff/blocked_periods` | `time_off` | Creates a Blocked period |
| `client.timeoff.blockedPeriods.delete({ path: { id } })` | `api.timeoff.blocked_period.delete(id:)` | DELETE | `/api/2027-01-01/resources/timeoff/blocked_periods/{id}` | `time_off` | Deletes a Blocked period |
| `client.timeoff.blockedPeriods.get({ path: { id } })` | `api.timeoff.blocked_period.get(id:)` | GET | `/api/2027-01-01/resources/timeoff/blocked_periods/{id}` | `time_off` | Reads a single Blocked period |
| `client.timeoff.blockedPeriods.update({ path: { id }, body })` | `api.timeoff.blocked_period.update(id:)` | PUT | `/api/2027-01-01/resources/timeoff/blocked_periods/{id}` | `time_off` | Updates a Blocked period |
| `client.timeoff.frenchLeaveDayCounts.list()` | `api.timeoff.french_leave_day_count.list(include_deleted:)` | GET | `/api/2027-01-01/resources/timeoff/french_leave_day_counts` | `time_off` | Reads all French leave day counts |
| `client.timeoff.leaveChangeRequests.list()` | — | GET | `/api/2027-01-01/resources/timeoff/leave_change_requests` | `time_off` | Reads leave change requests |
| `client.timeoff.leaveChangeRequests.create({ body })` | — | POST | `/api/2027-01-01/resources/timeoff/leave_change_requests` | `time_off` | Requests a change to an approved leave |
| `client.timeoff.leaveChangeRequests.delete({ path: { id } })` | — | DELETE | `/api/2027-01-01/resources/timeoff/leave_change_requests/{id}` | `time_off` | Withdraws a leave change request |
| `client.timeoff.leaveChangeRequests.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/timeoff/leave_change_requests/{id}` | `time_off` | Reads leave change requests |
| `client.timeoff.leaveTypes.list()` | `api.timeoff.leave_type.list` | GET | `/api/2027-01-01/resources/timeoff/leave_types` | `time_off` | Reads all Leave types |
| `client.timeoff.leaveTypes.create({ body })` | `api.timeoff.leave_type.create` | POST | `/api/2027-01-01/resources/timeoff/leave_types` | `time_off` | Creates a Leave type |
| `client.timeoff.leaveTypes.get({ path: { id } })` | `api.timeoff.leave_type.get(id:)` | GET | `/api/2027-01-01/resources/timeoff/leave_types/{id}` | `time_off` | Reads a single Leave type |
| `client.timeoff.leaveTypes.update({ path: { id }, body })` | `api.timeoff.leave_type.update(id:)` | PUT | `/api/2027-01-01/resources/timeoff/leave_types/{id}` | `time_off` | Updates a Leave type |
| `client.timeoff.leaves.list()` | `api.timeoff.leave.list(include_deleted_leaves:)` | GET | `/api/2027-01-01/resources/timeoff/leaves` | `time_off` | Reads all Leaves |
| `client.timeoff.leaves.create({ body })` | `api.timeoff.leave.create` | POST | `/api/2027-01-01/resources/timeoff/leaves` | `time_off` | Creates a Leave |
| `client.timeoff.leaves.approve` | `api.timeoff.leave.approve` | POST | `/api/2027-01-01/resources/timeoff/leaves/approve` | `time_off` | Approves a Leave |
| `client.timeoff.leaves.approveAll` | `api.timeoff.leave.approve_all` | POST | `/api/2027-01-01/resources/timeoff/leaves/approve_all` | `time_off` | Approve alls a Leave |
| `client.timeoff.leaves.bulkCreate` | — | POST | `/api/2027-01-01/resources/timeoff/leaves/bulk_create` | `time_off` | Bulk creates a Leave |
| `client.timeoff.leaves.bulkDelete` | `api.timeoff.leave.bulk_delete` | POST | `/api/2027-01-01/resources/timeoff/leaves/bulk_delete` | `time_off` | Bulk deletes a Leave |
| `client.timeoff.leaves.bulkUpdate` | — | POST | `/api/2027-01-01/resources/timeoff/leaves/bulk_update` | `time_off` | Bulk updates a Leave |
| `client.timeoff.leaves.reject` | `api.timeoff.leave.reject` | POST | `/api/2027-01-01/resources/timeoff/leaves/reject` | `time_off` | Rejects a Leave |
| `client.timeoff.leaves.delete({ path: { id } })` | `api.timeoff.leave.delete(id:)` | DELETE | `/api/2027-01-01/resources/timeoff/leaves/{id}` | `time_off` | Deletes a Leave |
| `client.timeoff.leaves.get({ path: { id } })` | `api.timeoff.leave.get(id:)` | GET | `/api/2027-01-01/resources/timeoff/leaves/{id}` | `time_off` | Reads a single Leave |
| `client.timeoff.leaves.update({ path: { id }, body })` | `api.timeoff.leave.update(id:)` | PUT | `/api/2027-01-01/resources/timeoff/leaves/{id}` | `time_off` | Updates a Leave |
| `client.timeoff.policies.list()` | `api.timeoff.policy.list` | GET | `/api/2027-01-01/resources/timeoff/policies` | `time_off` | Reads all Policies |
| `client.timeoff.policies.create({ body })` | `api.timeoff.policy.create` | POST | `/api/2027-01-01/resources/timeoff/policies` | `time_off` | Creates a Policy |
| `client.timeoff.policies.delete({ path: { id } })` | `api.timeoff.policy.delete(id:)` | DELETE | `/api/2027-01-01/resources/timeoff/policies/{id}` | `time_off` | Deletes a Policy |
| `client.timeoff.policies.get({ path: { id } })` | `api.timeoff.policy.get(id:)` | GET | `/api/2027-01-01/resources/timeoff/policies/{id}` | `time_off` | Reads a single Policy |
| `client.timeoff.policies.update({ path: { id }, body })` | `api.timeoff.policy.update(id:)` | PUT | `/api/2027-01-01/resources/timeoff/policies/{id}` | `time_off` | Updates a Policy |
| `client.timeoff.policyAssignments.list()` | `api.timeoff.policy_assignment.list` | GET | `/api/2027-01-01/resources/timeoff/policy_assignments` | `time_off` | Reads all Policy assignments |
| `client.timeoff.policyAssignments.create({ body })` | `api.timeoff.policy_assignment.create` | POST | `/api/2027-01-01/resources/timeoff/policy_assignments` | `time_off` | Creates a Policy assignment |
| `client.timeoff.policyAssignments.delete({ path: { id } })` | `api.timeoff.policy_assignment.delete(id:)` | DELETE | `/api/2027-01-01/resources/timeoff/policy_assignments/{id}` | `time_off` | Deletes a Policy assignment |
| `client.timeoff.policyAssignments.get({ path: { id } })` | `api.timeoff.policy_assignment.get(id:)` | GET | `/api/2027-01-01/resources/timeoff/policy_assignments/{id}` | `time_off` | Reads a single Policy assignment |
| `client.timeoff.policyAssignments.update({ path: { id }, body })` | `api.timeoff.policy_assignment.update(id:)` | PUT | `/api/2027-01-01/resources/timeoff/policy_assignments/{id}` | `time_off` | Updates a Policy assignment |
| `client.timeoff.policyTimelines.list()` | `api.timeoff.policy_timeline.list(employee_id:, reference_date:)` | GET | `/api/2027-01-01/resources/timeoff/policy_timelines` | `time_off` | Reads all Policy timelines |

## trainings

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.trainings.categories.list()` | `api.trainings.category.list` | GET | `/api/2027-01-01/resources/trainings/categories` | `trainings` | Reads all Categories |
| `client.trainings.categories.create({ body })` | `api.trainings.category.create` | POST | `/api/2027-01-01/resources/trainings/categories` | `trainings` | Creates a Category |
| `client.trainings.categories.delete({ path: { id } })` | `api.trainings.category.delete(id:)` | DELETE | `/api/2027-01-01/resources/trainings/categories/{id}` | `trainings` | Deletes a Category |
| `client.trainings.categories.get({ path: { id } })` | `api.trainings.category.get(id:)` | GET | `/api/2027-01-01/resources/trainings/categories/{id}` | `trainings` | Reads a single Category |
| `client.trainings.sessionAccessMemberships.list()` | `api.trainings.session_access_membership.list(session_id:)` | GET | `/api/2027-01-01/resources/trainings/session_access_memberships` | `trainings` | Reads all Session access memberships |
| `client.trainings.sessionAccessMemberships.bulkCreate` | `api.trainings.session_access_membership.bulk_create` | POST | `/api/2027-01-01/resources/trainings/session_access_memberships/bulk_create` | `trainings` | Bulk creates a Session access membership |
| `client.trainings.sessionAccessMemberships.bulkDestroy` | `api.trainings.session_access_membership.bulk_destroy` | POST | `/api/2027-01-01/resources/trainings/session_access_memberships/bulk_destroy` | `trainings` | Bulk destroys a Session access membership |
| `client.trainings.sessionAccessMemberships.get({ path: { id } })` | `api.trainings.session_access_membership.get(id:)` | GET | `/api/2027-01-01/resources/trainings/session_access_memberships/{id}` | `trainings` | Reads a single Session access membership |
| `client.trainings.sessionAttendances.list()` | `api.trainings.session_attendance.list` | GET | `/api/2027-01-01/resources/trainings/session_attendances` | `trainings` | Reads all Session attendances |
| `client.trainings.sessionAttendances.bulkUpdate` | `api.trainings.session_attendance.bulk_update` | POST | `/api/2027-01-01/resources/trainings/session_attendances/bulk_update` | `trainings` | Bulk update session attendances |
| `client.trainings.sessionAttendances.get({ path: { id } })` | `api.trainings.session_attendance.get(id:)` | GET | `/api/2027-01-01/resources/trainings/session_attendances/{id}` | `trainings` | Reads a single Session attendance |
| `client.trainings.sessions.list()` | `api.trainings.session.list` | GET | `/api/2027-01-01/resources/trainings/sessions` | `trainings` | Reads all Sessions |
| `client.trainings.sessions.create({ body })` | `api.trainings.session.create` | POST | `/api/2027-01-01/resources/trainings/sessions` | `trainings` | Create a new training session |
| `client.trainings.sessions.delete({ path: { id } })` | `api.trainings.session.delete(id:)` | DELETE | `/api/2027-01-01/resources/trainings/sessions/{id}` | `trainings` | Deletes a Session |
| `client.trainings.sessions.get({ path: { id } })` | `api.trainings.session.get(id:)` | GET | `/api/2027-01-01/resources/trainings/sessions/{id}` | `trainings` | Reads a single Session |
| `client.trainings.sessions.update({ path: { id }, body })` | `api.trainings.session.update(id:)` | PUT | `/api/2027-01-01/resources/trainings/sessions/{id}` | `trainings` | Update training session |
| `client.trainings.trainingClassMemberships.list()` | — | GET | `/api/2027-01-01/resources/trainings/training_class_memberships` | `trainings` | Reads all Training class memberships |
| `client.trainings.trainingClassMemberships.bulkCreate` | — | POST | `/api/2027-01-01/resources/trainings/training_class_memberships/bulk_create` | `trainings` | Bulk creates a Training class membership |
| `client.trainings.trainingClassMemberships.bulkDelete` | — | POST | `/api/2027-01-01/resources/trainings/training_class_memberships/bulk_delete` | `trainings` | Bulk deletes a Training class membership |
| `client.trainings.trainingClassMemberships.get({ path: { id } })` | — | GET | `/api/2027-01-01/resources/trainings/training_class_memberships/{id}` | `trainings` | Reads a single Training class membership |
| `client.trainings.trainingClasses.list()` | `api.trainings.training_class.list` | GET | `/api/2027-01-01/resources/trainings/training_classes` | `trainings` | Reads all Training classes |
| `client.trainings.trainingClasses.create({ body })` | `api.trainings.training_class.create` | POST | `/api/2027-01-01/resources/trainings/training_classes` | `trainings` | Creates a Training class |
| `client.trainings.trainingClasses.delete({ path: { id } })` | `api.trainings.training_class.delete(id:)` | DELETE | `/api/2027-01-01/resources/trainings/training_classes/{id}` | `trainings` | Deletes a Training class |
| `client.trainings.trainingClasses.get({ path: { id } })` | `api.trainings.training_class.get(id:)` | GET | `/api/2027-01-01/resources/trainings/training_classes/{id}` | `trainings` | Reads a single Training class |
| `client.trainings.trainingClasses.update({ path: { id }, body })` | `api.trainings.training_class.update(id:)` | PUT | `/api/2027-01-01/resources/trainings/training_classes/{id}` | `trainings` | Updates a Training class |
| `client.trainings.trainingMemberships.list()` | `api.trainings.training_membership.list(due_date:)` | GET | `/api/2027-01-01/resources/trainings/training_memberships` | `trainings` | Reads all Training memberships |
| `client.trainings.trainingMemberships.bulkCreate` | `api.trainings.training_membership.bulk_create` | POST | `/api/2027-01-01/resources/trainings/training_memberships/bulk_create` | `trainings` | Bulk creates a Training membership |
| `client.trainings.trainingMemberships.bulkDestroy` | `api.trainings.training_membership.bulk_destroy` | POST | `/api/2027-01-01/resources/trainings/training_memberships/bulk_destroy` | `trainings` | Bulk destroys a Training membership |
| `client.trainings.trainingMemberships.get({ path: { id } })` | `api.trainings.training_membership.get(id:)` | GET | `/api/2027-01-01/resources/trainings/training_memberships/{id}` | `trainings` | Reads a single Training membership |
| `client.trainings.trainingMemberships.update({ path: { id }, body })` | `api.trainings.training_membership.update(id:)` | PUT | `/api/2027-01-01/resources/trainings/training_memberships/{id}` | API key only | Updates a Training membership |
| `client.trainings.trainings.list()` | `api.trainings.training.list` | GET | `/api/2027-01-01/resources/trainings/trainings` | `trainings` | Reads all Trainings |
| `client.trainings.trainings.create({ body })` | `api.trainings.training.create` | POST | `/api/2027-01-01/resources/trainings/trainings` | `trainings` | Creates a Training |
| `client.trainings.trainings.bulkDelete` | `api.trainings.training.bulk_delete` | POST | `/api/2027-01-01/resources/trainings/trainings/bulk_delete` | `trainings` | Bulk deletes a Training |
| `client.trainings.trainings.bulkUpdateCatalog` | `api.trainings.training.bulk_update_catalog` | POST | `/api/2027-01-01/resources/trainings/trainings/bulk_update_catalog` | `trainings` | Bulk update catalogs a Training |
| `client.trainings.trainings.updateStatus` | `api.trainings.training.update_status` | POST | `/api/2027-01-01/resources/trainings/trainings/update_status` | `trainings` | Update statuses a Training |
| `client.trainings.trainings.delete({ path: { id } })` | `api.trainings.training.delete(id:)` | DELETE | `/api/2027-01-01/resources/trainings/trainings/{id}` | `trainings` | Deletes a Training |
| `client.trainings.trainings.get({ path: { id } })` | `api.trainings.training.get(id:)` | GET | `/api/2027-01-01/resources/trainings/trainings/{id}` | `trainings` | Reads a single Training |
| `client.trainings.trainings.update({ path: { id }, body })` | `api.trainings.training.update(id:)` | PUT | `/api/2027-01-01/resources/trainings/trainings/{id}` | `trainings` | Updates a Training |

## work_schedule

| SDK call (TS) | Ruby | HTTP | path | OAuth scope | summary |
| --- | --- | --- | --- | --- | --- |
| `client.workSchedule.dayConfigurations.list()` | `api.work_schedule.day_configuration.list` | GET | `/api/2027-01-01/resources/work_schedule/day_configurations` | `time_tracking` | Reads all Day configurations |
| `client.workSchedule.dayConfigurations.bulkCud` | `api.work_schedule.day_configuration.bulk_cud` | POST | `/api/2027-01-01/resources/work_schedule/day_configurations/bulk_cud` | `time_tracking` | Bulk cuds a Day configuration |
| `client.workSchedule.dayConfigurations.get({ path: { id } })` | `api.work_schedule.day_configuration.get(id:)` | GET | `/api/2027-01-01/resources/work_schedule/day_configurations/{id}` | `time_tracking` | Reads a single Day configuration |
| `client.workSchedule.overlapPeriods.list()` | `api.work_schedule.overlap_period.list` | GET | `/api/2027-01-01/resources/work_schedule/overlap_periods` | `time_tracking` | Reads all Overlap periods |
| `client.workSchedule.overlapPeriods.create({ body })` | `api.work_schedule.overlap_period.create` | POST | `/api/2027-01-01/resources/work_schedule/overlap_periods` | `time_tracking` | Creates an Overlap period |
| `client.workSchedule.overlapPeriods.delete({ path: { id } })` | `api.work_schedule.overlap_period.delete(id:)` | DELETE | `/api/2027-01-01/resources/work_schedule/overlap_periods/{id}` | `time_tracking` | Deletes an Overlap period |
| `client.workSchedule.overlapPeriods.get({ path: { id } })` | `api.work_schedule.overlap_period.get(id:)` | GET | `/api/2027-01-01/resources/work_schedule/overlap_periods/{id}` | `time_tracking` | Reads a single Overlap period |
| `client.workSchedule.overlapPeriods.update({ path: { id }, body })` | `api.work_schedule.overlap_period.update(id:)` | PUT | `/api/2027-01-01/resources/work_schedule/overlap_periods/{id}` | `time_tracking` | Updates an Overlap period |
| `client.workSchedule.schedules.list()` | `api.work_schedule.schedule.list(with_employee_ids:, with_periods:)` | GET | `/api/2027-01-01/resources/work_schedule/schedules` | `time_tracking` | Reads all Schedules |
| `client.workSchedule.schedules.create({ body })` | `api.work_schedule.schedule.create` | POST | `/api/2027-01-01/resources/work_schedule/schedules` | `time_tracking` | Creates a Schedule |
| `client.workSchedule.schedules.toggleArchive` | `api.work_schedule.schedule.toggle_archive` | POST | `/api/2027-01-01/resources/work_schedule/schedules/toggle_archive` | `time_tracking` | Toggle archives a Schedule |
| `client.workSchedule.schedules.get({ path: { id } })` | `api.work_schedule.schedule.get(id:)` | GET | `/api/2027-01-01/resources/work_schedule/schedules/{id}` | `time_tracking` | Reads a single Schedule |
| `client.workSchedule.schedules.update({ path: { id }, body })` | `api.work_schedule.schedule.update(id:)` | PUT | `/api/2027-01-01/resources/work_schedule/schedules/{id}` | `time_tracking` | Updates a Schedule |
