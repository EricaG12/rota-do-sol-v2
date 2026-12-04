CREATE TABLE `sites_establishments` (
	`id` text PRIMARY KEY NOT NULL,
	`owner_id` text NOT NULL,
	`name` text NOT NULL,
	`category` text NOT NULL,
	`region` text NOT NULL,
	`description` text NOT NULL,
	`address` text NOT NULL,
	`phone` text,
	`website` text,
	`status` text DEFAULT 'draft' NOT NULL,
	`version` integer DEFAULT 1 NOT NULL,
	`publication_status` text DEFAULT 'hidden' NOT NULL,
	`approved_snapshot` text,
	`review_note` text,
	`created_at` text NOT NULL,
	`updated_at` text NOT NULL,
	FOREIGN KEY (`owner_id`) REFERENCES `sites_profiles`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE INDEX `sites_est_owner` ON `sites_establishments` (`owner_id`);--> statement-breakpoint
CREATE INDEX `sites_est_queue` ON `sites_establishments` (`status`,`updated_at`);--> statement-breakpoint
CREATE TABLE `sites_images` (
	`id` text PRIMARY KEY NOT NULL,
	`establishment_id` text NOT NULL,
	`object_key` text NOT NULL,
	`content_type` text NOT NULL,
	`size` integer NOT NULL,
	`width` integer NOT NULL,
	`height` integer NOT NULL,
	`created_at` text NOT NULL,
	FOREIGN KEY (`establishment_id`) REFERENCES `sites_establishments`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE UNIQUE INDEX `sites_images_object_key_unique` ON `sites_images` (`object_key`);--> statement-breakpoint
CREATE INDEX `sites_img_est` ON `sites_images` (`establishment_id`);--> statement-breakpoint
CREATE TABLE `sites_limits` (
	`key` text PRIMARY KEY NOT NULL,
	`count` integer NOT NULL,
	`window_start` integer NOT NULL
);
--> statement-breakpoint
CREATE TABLE `sites_reviews` (
	`id` text PRIMARY KEY NOT NULL,
	`establishment_id` text NOT NULL,
	`actor_id` text NOT NULL,
	`action` text NOT NULL,
	`note` text,
	`version` integer NOT NULL,
	`created_at` text NOT NULL,
	FOREIGN KEY (`establishment_id`) REFERENCES `sites_establishments`(`id`) ON UPDATE no action ON DELETE no action,
	FOREIGN KEY (`actor_id`) REFERENCES `sites_profiles`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE INDEX `sites_review_est` ON `sites_reviews` (`establishment_id`);