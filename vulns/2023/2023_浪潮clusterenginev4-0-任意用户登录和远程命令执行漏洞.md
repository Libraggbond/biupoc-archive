---
title: 浪潮ClusterEngineV4.0 任意用户登录和远程命令执行漏洞
cve: ''
severity: 严重
type: 账户认证体系漏洞
vendor: 浪潮
product: Gin
published: '2023-09-11 15:45:06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YajTMo0pOJGmUlDt9rBa80lDV8gbHbEZ38FsSIGnrSEFv6ob15PjApA3kwjL4N0_ZE1tRCG2keJ3wW86elJgkbIuK_GfRX-r9AvWmXbeLeOkhxTPcP2Zc0nVQRvVQgHs
references:
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E6%B5%AA%E6%BD%AEClusterEngineV4.0%20sysShell%20%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/YinWC/2021hvv_vul/blob/master/0411/%E6%B5%AA%E6%BD%AE%20ClusterEngineV4.0%20%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%B5%AA%E6%BD%AEClusterEngineV4.0-sysShell-%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/%E6%B5%AA%E6%BD%AE
- https://cn-sec.com/archives/534801.html
- https://cn-sec.com/archives/372376.html
- https://cve.imfht.com/poc_detail/83fc71ba035b30634d136568ea0679a9ea990a45
- https://github.com/NS-Sp4ce/Inspur/tree/master/ClusterEngineV4.0%20Vul
- https://blog.csdn.net/DUANYU23/article/details/115499280
- https://cn-sec.com/archives/tag/%E6%B5%AA%E6%BD%AEclusterenginev4-0%E6%BC%8F%E6%B4%9E
---

# 浪潮ClusterEngineV4.0 任意用户登录和远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YajTMo0pOJGmUlDt9rBa80lDV8gbHbEZ38FsSIGnrSEFv6ob15PjApA3kwjL4N0_ZE1tRCG2keJ3wW86elJgkbIuK_GfRX-r9AvWmXbeLeOkhxTPcP2Zc0nVQRvVQgHs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：账户认证体系漏洞
- **影响产品**：Gin
- **收录日期**：2023-09-11 15:45:06
- **PoC 状态**：Not yet public

## 描述

2021攻防演习期间，浪潮ClusterEngineV4.0 被爆存在任意用户登录漏洞和远程命令执行漏洞，构造恶意的用户名和密码即可获取后台权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E6%B5%AA%E6%BD%AEClusterEngineV4.0%20sysShell%20%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://github.com/YinWC/2021hvv_vul/blob/master/0411/%E6%B5%AA%E6%BD%AE%20ClusterEngineV4.0%20%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%B5%AA%E6%BD%AEClusterEngineV4.0-sysShell-%E4%BB%BB%E6%84%8F%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/%E6%B5%AA%E6%BD%AE
- https://cn-sec.com/archives/534801.html
- https://cn-sec.com/archives/372376.html
- https://cve.imfht.com/poc_detail/83fc71ba035b30634d136568ea0679a9ea990a45
- https://github.com/NS-Sp4ce/Inspur/tree/master/ClusterEngineV4.0%20Vul
- https://blog.csdn.net/DUANYU23/article/details/115499280
- https://cn-sec.com/archives/tag/%E6%B5%AA%E6%BD%AEclusterenginev4-0%E6%BC%8F%E6%B4%9E
