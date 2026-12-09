---
title: OpenClaw Gateway 存在未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: OpenClaw Gateway
published: '2026-02-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WWPACeX1VDaDA3oIe42Ye10REpEj5idRoLlhW_wK6mL4cIaB9YtNds0SYlgeQYJPzjeD7jSrj2ZYo_ek4WVRJLfJ8RZsQ8E
references:
- https://zhuanlan.zhihu.com/p/2019720396883142130
- https://app.xinhuanet.com/news/article.html?articleId=438f93fdded07cd87aebdde90722ff37
- https://zhuanlan.zhihu.com/p/2006140788560643753
- https://x.com/PANews/status/2028332773648535830
- https://www.cnblogs.com/alohablogs/p/19687387
- https://cloud.tencent.com/developer/article/2644832
- https://finance.sina.com.cn/blockchain/roll/2026-03-02/doc-inhpqknr1505271.shtml
- https://zhuanlan.zhihu.com/p/2012211919331799246
- https://www.cnblogs.com/dc-s/p/19582235
- https://finance.sina.com.cn/wm/2026-03-23/doc-inhryhiv4209640.shtml
- https://blog.nsfocus.net/openclaw%E5%AE%89%E5%85%A8%E5%AE%9E%E6%88%98%E7%B3%BB%E5%88%97%E4%B8%89%EF%BC%9A%E5%88%A9%E7%94%A8%E7%BD%91%E5%85%B3%E5%8A%AB%E6%8C%81%E5%AE%9E%E7%8E%B0-openclaw%E6%8E%A7%E5%88%B6%E7%AB%AF1-click-rce/
- https://www.sentinelone.com/vulnerability-database/cve-2026-26327/
- https://www.rescana.com/post/clawjacked-vulnerability-in-openclaw-allows-malicious-websites-to-hijack-local-ai-agents-and-steal-d
- https://security.utoronto.ca/advisories/openclaw-vulnerability-notification/
- https://www.ithome.com.tw/news/173915
- https://github.com/jgamblin/OpenClawCVEs/
---

# OpenClaw Gateway 存在未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WWPACeX1VDaDA3oIe42Ye10REpEj5idRoLlhW_wK6mL4cIaB9YtNds0SYlgeQYJPzjeD7jSrj2ZYo_ek4WVRJLfJ8RZsQ8E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：OpenClaw Gateway
- **收录日期**：2026-02-03
- **PoC 状态**：Not yet public

## 描述

OpenClaw（曾用名 Clawdbot 或 Moltbot）是一款开源的AI 代理与自动化平台。OpenClaw的 Gateway 组件默认信任来自 localhost (127.0.0.1) 的连接，无需密码或令牌即可自动授权。当用户通过反向代理（如 Nginx、Caddy）将其部署到公网服务器时，所有外部请求经代理转发后源 IP 均显示为 127.0.0.1，导致 Gateway 将互联网流量误判为本地连接，从而导致跳过身份验证，攻击者可构造恶意请求利用相关功能执行任意代码控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/2019720396883142130
- https://app.xinhuanet.com/news/article.html?articleId=438f93fdded07cd87aebdde90722ff37
- https://zhuanlan.zhihu.com/p/2006140788560643753
- https://x.com/PANews/status/2028332773648535830
- https://www.cnblogs.com/alohablogs/p/19687387
- https://cloud.tencent.com/developer/article/2644832
- https://finance.sina.com.cn/blockchain/roll/2026-03-02/doc-inhpqknr1505271.shtml
- https://zhuanlan.zhihu.com/p/2012211919331799246
- https://www.cnblogs.com/dc-s/p/19582235
- https://finance.sina.com.cn/wm/2026-03-23/doc-inhryhiv4209640.shtml
- https://blog.nsfocus.net/openclaw%E5%AE%89%E5%85%A8%E5%AE%9E%E6%88%98%E7%B3%BB%E5%88%97%E4%B8%89%EF%BC%9A%E5%88%A9%E7%94%A8%E7%BD%91%E5%85%B3%E5%8A%AB%E6%8C%81%E5%AE%9E%E7%8E%B0-openclaw%E6%8E%A7%E5%88%B6%E7%AB%AF1-click-rce/
- https://www.sentinelone.com/vulnerability-database/cve-2026-26327/
- https://www.rescana.com/post/clawjacked-vulnerability-in-openclaw-allows-malicious-websites-to-hijack-local-ai-agents-and-steal-d
- https://security.utoronto.ca/advisories/openclaw-vulnerability-notification/
- https://www.ithome.com.tw/news/173915
- https://github.com/jgamblin/OpenClawCVEs/
