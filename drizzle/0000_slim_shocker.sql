CREATE TABLE `sites_contents` (
	`id` text PRIMARY KEY NOT NULL,
	`name` text NOT NULL,
	`category` text NOT NULL,
	`district` text NOT NULL,
	`description` text NOT NULL,
	`address` text NOT NULL,
	`status` text NOT NULL
);
--> statement-breakpoint
CREATE TABLE `sites_profiles` (
	`id` text PRIMARY KEY NOT NULL,
	`site_user_id` text NOT NULL,
	`name` text NOT NULL,
	`email` text NOT NULL,
	`phone` text,
	`role` text DEFAULT 'tourist' NOT NULL,
	`status` text DEFAULT 'active' NOT NULL,
	`terms_version` text,
	`terms_accepted_at` text,
	`created_at` text NOT NULL,
	`updated_at` text NOT NULL
);
--> statement-breakpoint
CREATE UNIQUE INDEX `sites_profiles_site_user_id_unique` ON `sites_profiles` (`site_user_id`);--> statement-breakpoint
CREATE TABLE `sites_settings` (
	`key` text PRIMARY KEY NOT NULL,
	`value` text NOT NULL
);
