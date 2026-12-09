---
title: WordPress plugin Element Pack Elementor Addons 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: wordpress
product: Element Pack Elementor Addons
published: '2024-11-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2rOSmd0_CE76WTa7WDDMQATHIZwlDJFaUH6bx_7tx7jx3qfqwrDvR7FceK-R39NWFycJFS_p1s4296VnHBvJHDCN2VR7tTBPzq0nXejHy-5DHcdc
references:
- https://patchstack.com/database/Wordpress/Plugin/bdthemes-element-pack-lite/vulnerability/wordpress-element-pack-elementor-addons-plugin-8-3-13-cross-site-request-forgery-csrf-vulnerability
- https://cve.imfht.com/detail/CVE-2025-5944
- https://wp-firewall.com/zh_cn/hardening-elementor-addons-against-cross-site-scripting-published-on-2026-04-08-cve-2026-4655/
- https://www.knowsafe.com/ti/info/0/987348
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-18919
- https://wpscan.com/plugin/bdthemes-element-pack-lite/
- https://avd.aliyun.com/detail?id=AVD-2024-5555
- https://managed-wp.com/zh_hk/blogs/hardening-elementor-addons-against-cross-site-scripting-cve20264655-2026-04-08/
- https://zone.ci/aliyun/ali_nvd/366975.html
- https://patchstack.com/database/Wordpress/Plugin/bdthemes-element-pack-lite/vulnerability/wordpress-element-pack-elementor-addons-header-footer-template-library-dynamic-grid-carousel-remote-arrows-plugin-5-7-5-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2026-4655/
- https://wordpress.org/plugins/bdthemes-element-pack-lite/
- https://github.com/advisories/GHSA-7gg4-p3gv-m4fh
- https://www.rapid7.com/db/vulnerabilities/bdthemes-element-pack-lite-plugin-cve-2025-8100/
- https://research.cleantalk.org/cve-2024-10980/
---

# WordPress plugin Element Pack Elementor Addons 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2rOSmd0_CE76WTa7WDDMQATHIZwlDJFaUH6bx_7tx7jx3qfqwrDvR7FceK-R39NWFycJFS_p1s4296VnHBvJHDCN2VR7tTBPzq0nXejHy-5DHcdc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Element Pack Elementor Addons
- **收录日期**：2024-11-04
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Element Pack Elementor Addons 5.10.1版本及之前版本存在跨站脚本漏洞，该漏洞源于通过自定义图库小部件image_title参数进行存储型跨站脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://patchstack.com/database/Wordpress/Plugin/bdthemes-element-pack-lite/vulnerability/wordpress-element-pack-elementor-addons-plugin-8-3-13-cross-site-request-forgery-csrf-vulnerability
- https://cve.imfht.com/detail/CVE-2025-5944
- https://wp-firewall.com/zh_cn/hardening-elementor-addons-against-cross-site-scripting-published-on-2026-04-08-cve-2026-4655/
- https://www.knowsafe.com/ti/info/0/987348
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-18919
- https://wpscan.com/plugin/bdthemes-element-pack-lite/
- https://avd.aliyun.com/detail?id=AVD-2024-5555
- https://managed-wp.com/zh_hk/blogs/hardening-elementor-addons-against-cross-site-scripting-cve20264655-2026-04-08/
- https://zone.ci/aliyun/ali_nvd/366975.html
- https://patchstack.com/database/Wordpress/Plugin/bdthemes-element-pack-lite/vulnerability/wordpress-element-pack-elementor-addons-header-footer-template-library-dynamic-grid-carousel-remote-arrows-plugin-5-7-5-cross-site-scripting-xss-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2026-4655/
- https://wordpress.org/plugins/bdthemes-element-pack-lite/
- https://github.com/advisories/GHSA-7gg4-p3gv-m4fh
- https://www.rapid7.com/db/vulnerabilities/bdthemes-element-pack-lite-plugin-cve-2025-8100/
- https://research.cleantalk.org/cve-2024-10980/
