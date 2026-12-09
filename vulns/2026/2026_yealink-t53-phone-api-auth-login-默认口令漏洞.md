---
title: Yealink T53 Phone /api/auth/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: Yealink T53
published: '2026-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zV4F07hzrBpEoN3AOyBtUG5QvSUx4nGJRX4WsjzZ5SuWaJP1n3yfJk0WAmRH2tMT4kfq9YiYIrC07rmq8kdTSKj0GuII7O7P4pLgWYj9tA
references:
- https://www.yealink.com/en/onepage/the-yealink-phone-default-password-is-changed-or-forgotten
- https://support-cdn.yealink.com/attachment/upload/attachment/2017-6-23/3/254447a4-85d6-40af-aa0e-4986c93b9aa1/Yealink_IP_Phones_Configuration_Guide_for_User_Access_Level_V81_71.pdf
- https://www.yealink.com/en/blog/yealink-security-configuration
- https://blog.voipon.co.uk/security-vulnerability-affecting-yealink-phones/
- https://app.opencve.io/cve/?vendor=yealink
- https://www.reddit.com/r/sysadmin/comments/f08h2b/big_security_flaw_discovered_in_yealink_voip/
- https://support-cdn.yealink.com/attachment/upload/attachment/2020-7-23/3/3c40f13f-a7c7-4273-ae25-05315fa3dd26/Yealink+Security+Solution+White+Paper_V1.0.pdf
- https://helpdesk.telebroad.com/support/solutions/articles/4000165341-yealink-sip-t53-t53w-web-user-interface-access-connectivity-troubleshooting
- https://www.yealink.com/website-service/attachment/trust_center_resource/documents/20230920/20230920090458667f94a311b48d89f47133a07fe1631.pdf
---

# Yealink T53 Phone /api/auth/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zV4F07hzrBpEoN3AOyBtUG5QvSUx4nGJRX4WsjzZ5SuWaJP1n3yfJk0WAmRH2tMT4kfq9YiYIrC07rmq8kdTSKj0GuII7O7P4pLgWYj9tA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Yealink T53
- **收录日期**：2026-01-05
- **PoC 状态**：Not yet public

## 描述

Yealink T53W IP 电话设备中，/api/auth/login 接口存在默认口令风险，设备出厂时预置的默认账号密码未被强制修改，攻击者可通过使用默认凭证登录管理接口，从而获得设备管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.yealink.com/en/onepage/the-yealink-phone-default-password-is-changed-or-forgotten
- https://support-cdn.yealink.com/attachment/upload/attachment/2017-6-23/3/254447a4-85d6-40af-aa0e-4986c93b9aa1/Yealink_IP_Phones_Configuration_Guide_for_User_Access_Level_V81_71.pdf
- https://www.yealink.com/en/blog/yealink-security-configuration
- https://blog.voipon.co.uk/security-vulnerability-affecting-yealink-phones/
- https://app.opencve.io/cve/?vendor=yealink
- https://www.reddit.com/r/sysadmin/comments/f08h2b/big_security_flaw_discovered_in_yealink_voip/
- https://support-cdn.yealink.com/attachment/upload/attachment/2020-7-23/3/3c40f13f-a7c7-4273-ae25-05315fa3dd26/Yealink+Security+Solution+White+Paper_V1.0.pdf
- https://helpdesk.telebroad.com/support/solutions/articles/4000165341-yealink-sip-t53-t53w-web-user-interface-access-connectivity-troubleshooting
- https://www.yealink.com/website-service/attachment/trust_center_resource/documents/20230920/20230920090458667f94a311b48d89f47133a07fe1631.pdf
