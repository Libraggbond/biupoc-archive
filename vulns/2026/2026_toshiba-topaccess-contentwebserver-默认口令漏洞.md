---
title: Toshiba TopAccess /contentwebserver 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Toshiba TopAccess
published: '2026-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dcQb9npSOYUHBwAhyxAYN2ThWanoEibeu2DY-l__fov7mhuCgF2W5dTmOFRujVCkQKpWxO_APiIdKMPfUcTQfGYG_GSvc2bMnNSWjcpDO7gE
references:
- https://pierrekim.github.io/blog/2024-06-27-toshiba-mfp-40-vulnerabilities.html
- https://www.ctfiot.com/196701.html
- https://arknet.com.au/toshiba-default-passwords-topaccess/
- https://s4e.io/tools/toshiba-topaccess-default-login-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/topaccess/topaccess-default-login.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2024-27164
- https://www.toshibatec.com/information/20240531_01.html
- https://github.com/advisories/GHSA-wh5j-hm58-m4g2
- https://www.exploit-db.com/exploits/36238
---

# Toshiba TopAccess /contentwebserver 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dcQb9npSOYUHBwAhyxAYN2ThWanoEibeu2DY-l__fov7mhuCgF2W5dTmOFRujVCkQKpWxO_APiIdKMPfUcTQfGYG_GSvc2bMnNSWjcpDO7gE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Toshiba TopAccess
- **收录日期**：2026-04-17
- **PoC 状态**：Not yet public

## 描述

Toshiba TopAccess 是东芝（Toshiba）公司推出的一款专业的机架配线管理和基础架构监控软件平台，专为数据中心和机房环境设计。该产品提供全面的基础设施管理功能，包括电源分配单元（PDU）监控、机架空间规划、环境传感器监测（温度、湿度、门禁状态）、资产追踪和容量管理等核心功能。TopAccess 采用集中化管理架构，支持可视化拓扑展示、智能告警通知、工单流程管理和多租户权限控制，广泛应用于金融数据中心、企业机房、托管服务提供商和智能建筑等场景。Toshiba TopAccess 存在默认口令漏洞，攻击者可利用默认凭据登录系统管理后台，获取对基础设施管理系统的完全访问权限。可能导致：设备断电或过载、监控告警被屏蔽、数据被破坏或删除、敏感配置信息泄露、利用系统作为跳板进行内网渗透。由于系统用于关键基础设施场景，危害性较大。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pierrekim.github.io/blog/2024-06-27-toshiba-mfp-40-vulnerabilities.html
- https://www.ctfiot.com/196701.html
- https://arknet.com.au/toshiba-default-passwords-topaccess/
- https://s4e.io/tools/toshiba-topaccess-default-login-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/topaccess/topaccess-default-login.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2024-27164
- https://www.toshibatec.com/information/20240531_01.html
- https://github.com/advisories/GHSA-wh5j-hm58-m4g2
- https://www.exploit-db.com/exploits/36238
