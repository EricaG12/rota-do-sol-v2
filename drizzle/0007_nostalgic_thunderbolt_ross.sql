CREATE TABLE `rota_establishments` (
	`id` text PRIMARY KEY NOT NULL,
	`owner_id` text NOT NULL,
	`name` text NOT NULL,
	`category` text NOT NULL,
	`description` text NOT NULL,
	`address` text NOT NULL,
	`phone` text NOT NULL,
	`opening_hours` text NOT NULL,
	`status` text DEFAULT 'draft' NOT NULL,
	`version` integer DEFAULT 1 NOT NULL,
	`approved_snapshot` text,
	`review_note` text,
	`reviewed_by` text,
	`reviewed_at` text,
	`created_at` text NOT NULL,
	`updated_at` text NOT NULL,
	FOREIGN KEY (`owner_id`) REFERENCES `rota_registered_users`(`id`) ON UPDATE no action ON DELETE no action,
	FOREIGN KEY (`reviewed_by`) REFERENCES `rota_registered_users`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE INDEX `rota_est_owner` ON `rota_establishments` (`owner_id`);--> statement-breakpoint
CREATE INDEX `rota_est_queue` ON `rota_establishments` (`status`,`updated_at`);--> statement-breakpoint
CREATE TABLE `rota_establishment_events` (
	`id` text PRIMARY KEY NOT NULL,
	`establishment_id` text NOT NULL,
	`actor_id` text NOT NULL,
	`action` text NOT NULL,
	`from_status` text,
	`to_status` text NOT NULL,
	`version` integer NOT NULL,
	`created_at` text NOT NULL,
	FOREIGN KEY (`establishment_id`) REFERENCES `rota_establishments`(`id`) ON UPDATE no action ON DELETE no action,
	FOREIGN KEY (`actor_id`) REFERENCES `rota_registered_users`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE INDEX `rota_est_event` ON `rota_establishment_events` (`establishment_id`,`created_at`);--> statement-breakpoint
CREATE TABLE `rota_establishment_images` (
	`id` text PRIMARY KEY NOT NULL,
	`establishment_id` text NOT NULL,
	`object_key` text NOT NULL,
	`active` integer DEFAULT 1 NOT NULL,
	`content_type` text NOT NULL,
	`size` integer NOT NULL,
	`width` integer NOT NULL,
	`height` integer NOT NULL,
	`created_at` text NOT NULL,
	FOREIGN KEY (`establishment_id`) REFERENCES `rota_establishments`(`id`) ON UPDATE no action ON DELETE no action
);
--> statement-breakpoint
CREATE UNIQUE INDEX `rota_establishment_images_object_key_unique` ON `rota_establishment_images` (`object_key`);--> statement-breakpoint
CREATE INDEX `rota_image_est` ON `rota_establishment_images` (`establishment_id`);