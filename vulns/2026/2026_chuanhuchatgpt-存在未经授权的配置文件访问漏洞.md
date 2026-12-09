---
title: ChuanhuChatGPT 存在未经授权的配置文件访问漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: ChuanhuChatGPT
published: '2026-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ERErqCE0P6M9sRtSanhN1wFc2seuGHHuTWluUwH_OAPl5U9gvt6mOMXbxVjVQ3lFx-c0o2E0pV7hxhZkG0EEmEN83VrHj_Ies9kxYyacug8pLAaQMm4p
references:
- https://github.com/GaiZhenbiao/ChuanhuChatGPT/security/advisories/GHSA-j34w-9xr4-m9p8
- https://avd.aliyun.com/detail?id=AVD-2023-34094
- https://nvd.nist.gov/vuln/detail/CVE-2023-34094
- https://access.redhat.com/security/cve/cve-2023-34094
- https://cve.imfht.com/detail/CVE-2023-34094?lang=en
- http://opencve.cisoteria.com/cve?vendor=chuanhuchatgpt_project
- https://huntr.com/repos/gaizhenbiao/chuanhuchatgpt
---

# ChuanhuChatGPT 存在未经授权的配置文件访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ERErqCE0P6M9sRtSanhN1wFc2seuGHHuTWluUwH_OAPl5U9gvt6mOMXbxVjVQ3lFx-c0o2E0pV7hxhZkG0EEmEN83VrHj_Ies9kxYyacug8pLAaQMm4p) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：ChuanhuChatGPT
- **收录日期**：2026-03-11
- **PoC 状态**：Not yet public

## 描述

在 20230526 及之前版本中存在一个漏洞，当没有配置身份验证时，未经授权的用户可以访问私有部署的 ChuanhuChatGPT 项目的`config.json` 文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/GaiZhenbiao/ChuanhuChatGPT/security/advisories/GHSA-j34w-9xr4-m9p8
- https://avd.aliyun.com/detail?id=AVD-2023-34094
- https://nvd.nist.gov/vuln/detail/CVE-2023-34094
- https://access.redhat.com/security/cve/cve-2023-34094
- https://cve.imfht.com/detail/CVE-2023-34094?lang=en
- http://opencve.cisoteria.com/cve?vendor=chuanhuchatgpt_project
- https://huntr.com/repos/gaizhenbiao/chuanhuchatgpt
