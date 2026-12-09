---
title: FreePBX /admin/config.php 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: sangoma
product: FreePBX
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4iNo-1oADpS3fYNKjAxhr_PgO5LbPb2kWoOXzVbe7y0b5mCK8_ammP54P-qCLBWoI_wp58HtnCcB-jcj6ozpJlPqKkEcCI8
references:
- https://qkl.seebug.org/vuldb/ssvid-18963
- https://vulners.com/seebug/SSV:18963
- https://www.tenablecloud.cn/plugins/nessus/58088
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/freepbx-default-login.yaml
- https://community.freepbx.org/t/security-advisory-please-lock-down-your-administrator-access/107203
- https://horizon3.ai/attack-research/the-freepbx-rabbit-hole-cve-2025-66039-and-others/
- https://www.exploit-db.com/exploits/33442
---

# FreePBX /admin/config.php 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4iNo-1oADpS3fYNKjAxhr_PgO5LbPb2kWoOXzVbe7y0b5mCK8_ammP54P-qCLBWoI_wp58HtnCcB-jcj6ozpJlPqKkEcCI8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：FreePBX
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

FreePBX是由Sangoma公司开发和维护的开源IP PBX（Private Branch Exchange）电话交换系统，基于Asterisk通信框架构建，提供图形化管理界面、呼叫路由、语音信箱、IVR（交互式语音应答）、会议桥接、队列管理和SIP中继等核心功能，广泛应用于中小企业通信、呼叫中心、酒店物业和政府机构的电话系统部署。FreePBX默认管理员凭据为admin:admin，攻击者可利用该默认凭据登录管理后台，完全控制PBX系统，修改呼叫路由、窃听通话、篡改语音信箱和添加后门分机。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-18963
- https://vulners.com/seebug/SSV:18963
- https://www.tenablecloud.cn/plugins/nessus/58088
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/freepbx-default-login.yaml
- https://community.freepbx.org/t/security-advisory-please-lock-down-your-administrator-access/107203
- https://horizon3.ai/attack-research/the-freepbx-rabbit-hole-cve-2025-66039-and-others/
- https://www.exploit-db.com/exploits/33442
