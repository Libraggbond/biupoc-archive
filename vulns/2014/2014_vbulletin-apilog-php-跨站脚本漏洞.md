---
title: vBulletin‘/apilog.php’跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: vbulletin
product: vBulletin
published: '2014-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CblHI-tlbq4CNhG5rI7f-AeRaMZ0BbVede2BwJUjfu-z0c_QNwL7U-jvJJphi4vw284tL-xvPPJHPBPJPVT7olkMDnSf930
references: []
---

# vBulletin‘/apilog.php’跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CblHI-tlbq4CNhG5rI7f-AeRaMZ0BbVede2BwJUjfu-z0c_QNwL7U-jvJJphi4vw284tL-xvPPJHPBPJPVT7olkMDnSf930) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：vBulletin
- **收录日期**：2014-10-25
- **PoC 状态**：Not yet public

## 描述

vBulletin是美国Internet Brands和vBulletin Solutions公司共同开发的一款开源的商业Web论坛程序。 vBulletin 4.4.2及之前版本和5.0.x版本至5.0.5版本的admincp/apilog.php脚本中存在跨站脚本漏洞。远程攻击者可借助特制的XMLRPC API请求利用该漏洞注入任意Web脚本或HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
