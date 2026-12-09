---
title: eyoucms v1.0 Uploadify.php-任意文件上传
cve: ''
severity: 高危
type: 任意文件上传
vendor: eyoucms
product: eyoucms
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BrJov0taRP8187NfT1kW_nqQ0P_hNLZ4_DMGB0t3D1y-07hOGkQGMB_6T3-49DlhgdpM06XzqwLvhIpDVuh-SEy7ONCTpg
references:
- https://www.ddpoc.com/DVB-2021-226.html
---

# eyoucms v1.0 Uploadify.php-任意文件上传

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BrJov0taRP8187NfT1kW_nqQ0P_hNLZ4_DMGB0t3D1y-07hOGkQGMB_6T3-49DlhgdpM06XzqwLvhIpDVuh-SEy7ONCTpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：eyoucms
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】eyoucms v1.0 【涉及版本】 eyoucms v1.0 【漏洞描述】易优内容管理系统(EyouCms)以模板多、易优化、开源而闻名，是国内新锐的PHP开源网站管理系统。其1.0版本与上传图片相关代码页Uploadify.php存在漏洞，攻击者可以在未授权的情况下直接往/index.php/api/Uploadify/preview页面上传php代码的base64编码，即可成功上传webshell，获取服务器权限，对服务器在成极大威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-226.html
