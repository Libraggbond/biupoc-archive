---
title: Yacht /api/auth/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: Yacht
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uckq4oJVRSrdxYpSf9e5iRN44UOnB9VQMlkLBRq8whyDg0bfdkFeUkExzUXoC6i1xTZyZ8kjjy-W-y3gUmJRfDkNAQ
references:
- https://pentest-tools.com/vulnerabilities-exploits/yacht-default-login_27058
- https://dev.yacht.sh/docs/Installation/Install/
- https://docs.digitalocean.com/products/marketplace/catalog/yacht/
- https://mariushosting.com/how-to-install-yacht-on-your-synology-nas/
- https://github.com/OpenMediaVault-Plugin-Developers/openmediavault-omvextrasorg/issues/72
---

# Yacht /api/auth/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uckq4oJVRSrdxYpSf9e5iRN44UOnB9VQMlkLBRq8whyDg0bfdkFeUkExzUXoC6i1xTZyZ8kjjy-W-y3gUmJRfDkNAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Yacht
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

Yacht 是一款专注于模板管理和一键部署的容器管理工具界面。Yacht 存在管理员账户 admin@yacht.local/pass。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/yacht-default-login_27058
- https://dev.yacht.sh/docs/Installation/Install/
- https://docs.digitalocean.com/products/marketplace/catalog/yacht/
- https://mariushosting.com/how-to-install-yacht-on-your-synology-nas/
- https://github.com/OpenMediaVault-Plugin-Developers/openmediavault-omvextrasorg/issues/72
