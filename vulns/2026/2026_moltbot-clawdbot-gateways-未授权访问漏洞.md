---
title: Moltbot（Clawdbot）Gateways 未授权访问漏洞
cve: ''
severity: 严重
type: 未授权访问,热点
vendor: ''
product: Moltbot Clawdbot
published: '2026-01-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MLJdEP_g5FsypY6cYJBzSVuv_QIysCgaAl84Ty5KatrX6VS74vm50lInJOguS-FFkTE6A-vdbu1zdp_vnovwNJaJVg3cK3T-h5c
references:
- https://zhuanlan.zhihu.com/p/2000281617869055655
- https://avd.aliyun.com/detail?id=AVD-2026-1850319
- https://www.51cto.com/article/835421.html
- https://unifuncs.com/s/ENvn0gok
- https://www.cbish.com/keji/44534.html
- https://version-2.com.tw/2026/02/clawdbot-%E8%B3%87%E5%AE%89%E6%B7%B1%E5%BA%A6%E5%88%86%E6%9E%90%E5%A0%B1%E5%91%8A/
- https://www.huxiu.com/article/4832076.html
- https://developer.aliyun.com/article/1709385
- https://www.xugj520.cn/archives/clawdbot-gateway-security-hardening-guide.html
- https://www.ithome.com.tw/news/173641
- https://www.alibabacloud.com/blog/602844
- https://www.tenable.com/blog/agentic-ai-security-how-to-mitigate-clawdbot-moltbot-openclaw-vulnerabilities
- https://nvd.nist.gov/vuln/detail/CVE-2026-25253
- https://depthfirst.com/post/1-click-rce-to-steal-your-moltbot-data-and-keys
- https://www.secrss.com/articles/87367
---

# Moltbot（Clawdbot）Gateways 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MLJdEP_g5FsypY6cYJBzSVuv_QIysCgaAl84Ty5KatrX6VS74vm50lInJOguS-FFkTE6A-vdbu1zdp_vnovwNJaJVg3cK3T-h5c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问,热点
- **影响产品**：Moltbot Clawdbot
- **收录日期**：2026-01-29
- **PoC 状态**：Not yet public

## 描述

Clawdbot是一款流行的人工智能助手工具，可作为“数字管家”管理用户数据并集成多种第三方服务。该产品存在认证逻辑缺陷，当部署在NGINX或Caddy等反向代理之后且未配置gateway.trustedProxies时，所有外部请求的源IP地址会被代理服务器替换为127.0.0.1。由于Clawdbot的默认配置会信任来自localhost的连接并自动授予权限，导致外部攻击者无需任何凭证即可绕过认证机制，直接访问并控制Clawdbot实例。攻击者可借此通过提示注入、响应篡改等方式操纵AI助手，窃取其管理的包含大量第三方服务凭证在内的敏感遥测数据，危害性极高。鉴于其利用门槛低、可直接导致核心业务数据泄露，建议企业立即排查并修复所有暴露在公网的Clawdbot实例。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/2000281617869055655
- https://avd.aliyun.com/detail?id=AVD-2026-1850319
- https://www.51cto.com/article/835421.html
- https://unifuncs.com/s/ENvn0gok
- https://www.cbish.com/keji/44534.html
- https://version-2.com.tw/2026/02/clawdbot-%E8%B3%87%E5%AE%89%E6%B7%B1%E5%BA%A6%E5%88%86%E6%9E%90%E5%A0%B1%E5%91%8A/
- https://www.huxiu.com/article/4832076.html
- https://developer.aliyun.com/article/1709385
- https://www.xugj520.cn/archives/clawdbot-gateway-security-hardening-guide.html
- https://www.ithome.com.tw/news/173641
- https://www.alibabacloud.com/blog/602844
- https://www.tenable.com/blog/agentic-ai-security-how-to-mitigate-clawdbot-moltbot-openclaw-vulnerabilities
- https://nvd.nist.gov/vuln/detail/CVE-2026-25253
- https://depthfirst.com/post/1-click-rce-to-steal-your-moltbot-data-and-keys
- https://www.secrss.com/articles/87367
