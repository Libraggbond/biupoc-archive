---
title: 东方通 TongWeb /ejbserver/ejb 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 东方通
product: 东方通TongWeb
published: '2025-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/an9rzWq1LiUCHyjg-fhl-IBI3_34ATtH25nmuK9ACNfWFu-Cbki812EcOkU0UEGpLyLvCq-AqvDxXvbBT4n_jvzUn8vZqoNnW--0
references:
- https://github.com/ax1sX/SecurityList/blob/main/Server/TongWeb.md
- http://cn-sec.com/archives/tag/tongweb
- https://cn-sec.com/archives/1958325.html
- https://le1a.github.io/
- https://cn-sec.com/archives/4705389.html
- http://www.bmth666.cn/2026/04/15/TongWeb-ejbserver%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/index.html
- https://www.gm7.org/archives/33185
- https://www.ctfiot.com/282576.html
- https://www.oscs1024.com/hd/MPS-yobr-gm53
- https://security.zone.ci/secarticles/wx/502900.html
- https://cn-sec.com/archives/4959227.html
- https://www.gm7.org/archives/51682
- https://cn-sec.com/archives/4769866.html
---

# 东方通 TongWeb /ejbserver/ejb 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/an9rzWq1LiUCHyjg-fhl-IBI3_34ATtH25nmuK9ACNfWFu-Cbki812EcOkU0UEGpLyLvCq-AqvDxXvbBT4n_jvzUn8vZqoNnW--0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：东方通TongWeb
- **收录日期**：2025-11-26
- **PoC 状态**：Not yet public

## 描述

东方通-TongWeb是一款全面符合Java EE、Jakarta EE最新标准规范、轻量易于使用、性能强大、具有高可靠性和高安全性的应用服务器产品。东方通&nbsp;TongWeb 应用服务器的 ejbserver 接口存在反序列化漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ax1sX/SecurityList/blob/main/Server/TongWeb.md
- http://cn-sec.com/archives/tag/tongweb
- https://cn-sec.com/archives/1958325.html
- https://le1a.github.io/
- https://cn-sec.com/archives/4705389.html
- http://www.bmth666.cn/2026/04/15/TongWeb-ejbserver%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90/index.html
- https://www.gm7.org/archives/33185
- https://www.ctfiot.com/282576.html
- https://www.oscs1024.com/hd/MPS-yobr-gm53
- https://security.zone.ci/secarticles/wx/502900.html
- https://cn-sec.com/archives/4959227.html
- https://www.gm7.org/archives/51682
- https://cn-sec.com/archives/4769866.html
