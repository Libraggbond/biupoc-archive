---
title: Hikvision Web Server 操作系统命令注入漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: 海康威视
product: Hikvision Web Server
published: '2021-09-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/egRTi9nadhcIbaohlTpfbEQiQ1LGUbwxFoQskPycE01vnGo9LD_E0RdZz_yZIsFRlZ1vRfxBYp_7L3gdElFmXtxUVks-JP00cbf7wD8J
references:
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/20210919/
- https://stack.chaitin.com/vuldb/detail/fc1fbd8e-4888-445c-94d2-ce6833c38076
- https://nvd.nist.gov/vuln/detail/CVE-2021-36260
- https://blog.nsfocus.net/cve-2021-36260/
- https://github.com/hktalent/MyDocs/blob/main/HIKVISION%20DSIDSIPC%20%E7%AD%89%E8%AE%BE%E5%A4%87%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2021-36260.md
- https://zhuanlan.zhihu.com/p/412834399
- https://www.hikvision.com/en/support/cybersecurity/security-advisory/security-notification-command-injection-vulnerability-in-some-hikvision-products/security-notification-command-injection-vulnerability-in-some-hikvision-products/
- https://advisories.checkpoint.com/defense/advisories/public/2022/cpai-2021-1025.html/
---

# Hikvision Web Server 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/egRTi9nadhcIbaohlTpfbEQiQ1LGUbwxFoQskPycE01vnGo9LD_E0RdZz_yZIsFRlZ1vRfxBYp_7L3gdElFmXtxUVks-JP00cbf7wD8J) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Hikvision Web Server
- **收录日期**：2021-09-22
- **PoC 状态**：Not yet public

## 描述

Hikvision Web Server是中国海康威视（Hikvision）公司的一个Web服务器。用于解析协议，提供服务。 Hikvision Web Server 中存在操作系统命令注入漏洞，该漏洞源于输入验证不足。攻击者可利用该漏洞通过发送带有恶意命令的消息来发起命令注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/20210919/
- https://stack.chaitin.com/vuldb/detail/fc1fbd8e-4888-445c-94d2-ce6833c38076
- https://nvd.nist.gov/vuln/detail/CVE-2021-36260
- https://blog.nsfocus.net/cve-2021-36260/
- https://github.com/hktalent/MyDocs/blob/main/HIKVISION%20DSIDSIPC%20%E7%AD%89%E8%AE%BE%E5%A4%87%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2021-36260.md
- https://zhuanlan.zhihu.com/p/412834399
- https://www.hikvision.com/en/support/cybersecurity/security-advisory/security-notification-command-injection-vulnerability-in-some-hikvision-products/security-notification-command-injection-vulnerability-in-some-hikvision-products/
- https://advisories.checkpoint.com/defense/advisories/public/2022/cpai-2021-1025.html/
