---
title: 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/config/statWxApiRecord.do 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2026-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LQy8biIl1eVrPgmKm37L_l3wFUDLCmD1TR2Y054gFrpbOsi0UX6cOjEYbhM8XVr3sMJbSItPSEbMGb6d0NIWCtB5yFQQnpCpuy3AaFRIJGD5u-X8UW0MNl6Nao5Zlfk9YT8rqlrySiMpfeRRnbERAwpEGtOKXw
references:
- https://security.zone.ci/secarticles/wx/486257.html
- https://www.gm7.org/archives/30547
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
- https://zone.ci/aliyun/ali_nonvd/371272.html
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
---

# 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/config/statWxApiRecord.do 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LQy8biIl1eVrPgmKm37L_l3wFUDLCmD1TR2Y054gFrpbOsi0UX6cOjEYbhM8XVr3sMJbSItPSEbMGb6d0NIWCtB5yFQQnpCpuy3AaFRIJGD5u-X8UW0MNl6Nao5Zlfk9YT8rqlrySiMpfeRRnbERAwpEGtOKXw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2026-03-13
- **PoC 状态**：Not yet public

## 描述

系统&nbsp;/trwfe/login.jsp/.%2e/config/statWxApiRecord.do接口未经验证直接返回敏感业务数据，包含企业微信API调用记录、用户姓名、手机号、账号等个人信息。攻击者可通过该接口获取大量用户隐私数据，甚至可能结合泄露的API信息构造请求获取access_token，进而窃取token用于登录系统或调用企业微信敏感接口。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.zone.ci/secarticles/wx/486257.html
- https://www.gm7.org/archives/30547
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
- https://zone.ci/aliyun/ali_nonvd/371272.html
- https://cn-sec.com/archives/tag/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
