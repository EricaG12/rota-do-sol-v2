CREATE TABLE `rota_administrative_audit` (
	`id` text PRIMARY KEY NOT NULL,
	`actor_id` text NOT NULL,
	`target_user_id` text NOT NULL,
	`action` text NOT NULL,
	`request_id` text,
	`from_role` text,
	`to_role` text,
	`from_status` text,
	`to_status` text,
	`expected_version` integer,
	`result_version` integer,
	`reason` text NOT NULL,
	`created_at` text NOT NULL,
	FOREIGN KEY (`actor_id`) REFERENCES `rota_registered_users`(`id`) ON UPDATE no action ON DELETE no action,
	FOREIGN KEY (`target_user_id`) REFERENCES `rota_registered_users`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE INDEX `rota_admin_audit_actor` ON `rota_administrative_audit` (`actor_id`,`created_at`);--> statement-breakpoint
CREATE INDEX `rota_admin_audit_target` ON `rota_administrative_audit` (`target_user_id`,`created_at`);--> statement-breakpoint
ALTER TABLE `rota_registered_users` ADD `merchant_request_version` integer DEFAULT 1 NOT NULL;--> statement-breakpoint
ALTER TABLE `rota_registered_users` ADD `merchant_request_reviewed_by` text REFERENCES rota_registered_users(id);--> statement-breakpoint
ALTER TABLE `rota_registered_users` ADD `merchant_request_reviewed_at` text;--> statement-breakpoint
ALTER TABLE `rota_registered_users` ADD `merchant_request_review_note` text;