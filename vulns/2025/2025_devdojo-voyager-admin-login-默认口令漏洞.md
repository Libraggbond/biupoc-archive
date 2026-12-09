---
title: DevDojo Voyager /admin/login 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令
vendor: ''
product: DevDojo Voyager
published: '2025-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VMMTzsXr6OnTHvSa88jubMsD3ogXR97GRpZ62r1iy_e-R3-xHeC4pFKbXO6IYrpPD6MRyHsn9xkoDI17mGlO46uBZAT8mqlj7x8
references:
- https://pentest-tools.com/vulnerabilities-exploits/devdojo-voyager-default-login_26330
- https://s4e.io/tools/devdojo-voyager-default-login-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/devdojo/devdojo-voyager-default-login.yaml
- https://devdojo.com/post/tnylea/working-with-voyager-on-the-front-end
- https://github.com/the-control-group/voyager/issues/53
---

# DevDojo Voyager /admin/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VMMTzsXr6OnTHvSa88jubMsD3ogXR97GRpZ62r1iy_e-R3-xHeC4pFKbXO6IYrpPD6MRyHsn9xkoDI17mGlO46uBZAT8mqlj7x8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令
- **影响产品**：DevDojo Voyager
- **收录日期**：2025-04-25
- **PoC 状态**：Not yet public

## 描述

DevDojo Voyager 是一个功能强大且易于使用的 Laravel 后台管理系统，适合快速开发中小型项目的管理后台。系统默认提供的管理员账户（如 admin@admin.com 和默认密码 password）存在默认密码漏洞，攻击者可通过该漏洞登录后台并任意修改数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/devdojo-voyager-default-login_26330
- https://s4e.io/tools/devdojo-voyager-default-login-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/devdojo/devdojo-voyager-default-login.yaml
- https://devdojo.com/post/tnylea/working-with-voyager-on-the-front-end
- https://github.com/the-control-group/voyager/issues/53
