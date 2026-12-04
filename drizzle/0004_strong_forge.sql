CREATE TABLE `rota_registered_users` (
	`id` text PRIMARY KEY NOT NULL,
	`full_name` text NOT NULL,
	`username` text NOT NULL,
	`email` text NOT NULL,
	`password_hash` text NOT NULL,
	`role` text DEFAULT 'tourist' NOT NULL,
	`created_at` text NOT NULL,
	`updated_at` text NOT NULL,
	`terms_version` text NOT NULL,
	`terms_accepted_at` text NOT NULL
);
--> statement-breakpoint
CREATE UNIQUE INDEX `rota_registered_users_username_unique` ON `rota_registered_users` (`username`);--> statement-breakpoint
CREATE UNIQUE INDEX `rota_registered_users_email_unique` ON `rota_registered_users` (`email`);--> statement-breakpoint
CREATE TABLE `rota_registration_limits` (
	`key` text PRIMARY KEY NOT NULL,
	`count` integer NOT NULL,
	`expires_at` integer NOT NULL
);
