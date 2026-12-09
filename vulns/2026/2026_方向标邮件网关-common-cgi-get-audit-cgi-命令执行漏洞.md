---
title: 方向标邮件网关 /common/cgi/get_audit.cgi 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: ''
product: 方向标邮件网关
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-rS5RzZ0cb-D9UyS4feNs9pPvVeyuKKChZfCCRvWfBhIgYTSggmSW4G3Shuyg8MCYmEUacF7oNo3AYmOPBVfRXnfcX_bRGCJfDO7ETWjC8qrSmlUY_379Bfb3TKo
references:
- https://www.twcert.org.tw/en/cp-139-4119-0a67d-2.html
- https://cn-sec.com/archives/2907327.html
- https://www.freebuf.com/articles/vuls/464810.html
- https://devco.re/blog/2019/12/23/how-binary-dog-survives-in-web-world/
- https://www.twcert.org.tw/tw/cp-132-7885-a8013-1.html
- https://topic.alibabacloud.com/a/fast-client-email-quarkmail-remote-command-execution-vulnerability-and-repair_3_75_32819690.html
---

# 方向标邮件网关 /common/cgi/get_audit.cgi 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-rS5RzZ0cb-D9UyS4feNs9pPvVeyuKKChZfCCRvWfBhIgYTSggmSW4G3Shuyg8MCYmEUacF7oNo3AYmOPBVfRXnfcX_bRGCJfDO7ETWjC8qrSmlUY_379Bfb3TKo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：方向标邮件网关
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

方向标邮件网关是一款专业的企业级邮件安全管理产品，提供邮件过滤、垃圾邮件拦截、邮件审计、病毒扫描等功能，帮助企业保护邮件系统安全。方向标邮件网关 /common/cgi/get_audit.cgi 接口存在命令执行漏洞，攻击者可通过构造恶意请求在目标服务器上执行系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.twcert.org.tw/en/cp-139-4119-0a67d-2.html
- https://cn-sec.com/archives/2907327.html
- https://www.freebuf.com/articles/vuls/464810.html
- https://devco.re/blog/2019/12/23/how-binary-dog-survives-in-web-world/
- https://www.twcert.org.tw/tw/cp-132-7885-a8013-1.html
- https://topic.alibabacloud.com/a/fast-client-email-quarkmail-remote-command-execution-vulnerability-and-repair_3_75_32819690.html
