---
title: Homebridge存在默认口令
cve: ''
severity: 高危
type: 弱口令
vendor: homebridge
product: Homebridge
published: '2026-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EHZ8ebBRbONSkqW_PA_4pvLtcclcG_7OjGUmBIvg54X0XYxmKeJiu0lvHLV_UZ9Ioo3MWCcDtw
references:
- https://www.ddpoc.com/DVB-2026-11030.html
- https://pentest-tools.com/vulnerabilities-exploits/homebridge-default-admin-credentials_29078
- https://cloud.projectdiscovery.io/?template=homebridge-default-login
- https://www.momosec.cn/vulnerability
- https://blog.gitcode.com/298e032568e76f9f6a0da1e52bd716a5.html
- https://github.com/homebridge/homebridge-config-ui-x/issues/385
- https://sspai.com/post/59636
- https://www.modb.pro/db/228669
- https://github.com/homebridge/docker-homebridge/wiki/Homebridge-on-Raspberry-Pi/ec9eaee75dfc8063d5cfb68d07dc399eb80d310c
---

# Homebridge存在默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EHZ8ebBRbONSkqW_PA_4pvLtcclcG_7OjGUmBIvg54X0XYxmKeJiu0lvHLV_UZ9Ioo3MWCcDtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Homebridge
- **收录日期**：2026-03-27
- **PoC 状态**：Not yet public

## 描述

Homebridge存在默认口令，攻击者可以直接登录后台进行敏感操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11030.html
- https://pentest-tools.com/vulnerabilities-exploits/homebridge-default-admin-credentials_29078
- https://cloud.projectdiscovery.io/?template=homebridge-default-login
- https://www.momosec.cn/vulnerability
- https://blog.gitcode.com/298e032568e76f9f6a0da1e52bd716a5.html
- https://github.com/homebridge/homebridge-config-ui-x/issues/385
- https://sspai.com/post/59636
- https://www.modb.pro/db/228669
- https://github.com/homebridge/docker-homebridge/wiki/Homebridge-on-Raspberry-Pi/ec9eaee75dfc8063d5cfb68d07dc399eb80d310c
