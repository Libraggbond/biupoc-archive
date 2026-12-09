---
title: ILIAS LMS /ilias.php 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ilias
product: ILIAS LMS
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/R8YPac-CrcefHfDnGTQb0KD9ZTKc5-2z1D_SqKUHR-WuSZsI_QP2BTRob3e_HU4X4ffWy1fOmrJGBKjwKBsiFFEd
references:
- https://vulners.com/openvas/OPENVAS:1361412562310107313
- https://cloud.projectdiscovery.io/?template=ilias-default-login
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23525897823
- https://sec-consult.com/vulnerability-lab/advisory/multiple-high-risk-vulnerabilities-in-ilias-elearning-platform/
- https://srlabs.de/blog/breaking-ilias-part-2-three-to-rce
- https://insinuator.net/2024/05/security-advisory-achieving-php-code-execution-in-ilias-elearning-lms-before-v7-30-v8-11-v9-1/
- https://ubos.tech/news/ilias-lms-remote-code-execution-vulnerabilities-critical-security-update/
- https://docu.ilias.de/ilias.php?baseClass=illmpresentationgui&cmd=layout&ref_id=367&obj_id=56864
---

# ILIAS LMS /ilias.php 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/R8YPac-CrcefHfDnGTQb0KD9ZTKc5-2z1D_SqKUHR-WuSZsI_QP2BTRob3e_HU4X4ffWy1fOmrJGBKjwKBsiFFEd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：ILIAS LMS
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

ILIAS 是一个开源的、基于 Web 的学习管理系统 (LMS)，用于创建和管理在线学习课程。该系统被发现存在默认管理员凭据 (root:homer)，该凭据在安装后未强制修改或移除。攻击者利用此缺陷可直接登录系统后台，获得对课程、用户及系统配置的完全管理权限，从而完全控制学习平台，窃取或篡改所有学习数据。该漏洞利用门槛极低，危害极大，建议所有使用 ILIAS 的组织立即检查并修改默认凭据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulners.com/openvas/OPENVAS:1361412562310107313
- https://cloud.projectdiscovery.io/?template=ilias-default-login
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/23525897823
- https://sec-consult.com/vulnerability-lab/advisory/multiple-high-risk-vulnerabilities-in-ilias-elearning-platform/
- https://srlabs.de/blog/breaking-ilias-part-2-three-to-rce
- https://insinuator.net/2024/05/security-advisory-achieving-php-code-execution-in-ilias-elearning-lms-before-v7-30-v8-11-v9-1/
- https://ubos.tech/news/ilias-lms-remote-code-execution-vulnerabilities-critical-security-update/
- https://docu.ilias.de/ilias.php?baseClass=illmpresentationgui&cmd=layout&ref_id=367&obj_id=56864
