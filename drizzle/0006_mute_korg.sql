ALTER TABLE `rota_registered_users` ADD `merchant_request_id` text;--> statement-breakpoint
ALTER TABLE `rota_registered_users` ADD `merchant_request_status` text;--> statement-breakpoint
ALTER TABLE `rota_registered_users` ADD `merchant_request_created_at` text;--> statement-breakpoint
ALTER TABLE `rota_registered_users` ADD `merchant_request_updated_at` text;--> statement-breakpoint
CREATE UNIQUE INDEX `rota_registered_users_merchant_request_id_unique` ON `rota_registered_users` (`merchant_request_id`);