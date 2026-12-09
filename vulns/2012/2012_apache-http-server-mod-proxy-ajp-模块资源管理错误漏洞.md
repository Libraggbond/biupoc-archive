---
title: Apache HTTP Server ‘mod_proxy_ajp’模块资源管理错误漏洞
cve: ''
severity: 低危
type: 其他
vendor: apache
product: HTTP
published: '2012-12-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Xa3jRpEyb4W6ITd9evDqyZfi63M8x7TexdZvNOx5bHUCF8oblz1whBc987uBd8QybgpzCDuAiKNv0bodeIEBI8I4PviZ6R1bGPcqKsqrj1SZsArhx1hmWcN9ZkCv0rg
references: []
---

# Apache HTTP Server ‘mod_proxy_ajp’模块资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Xa3jRpEyb4W6ITd9evDqyZfi63M8x7TexdZvNOx5bHUCF8oblz1whBc987uBd8QybgpzCDuAiKNv0bodeIEBI8I4PviZ6R1bGPcqKsqrj1SZsArhx1hmWcN9ZkCv0rg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：其他
- **影响产品**：HTTP
- **收录日期**：2012-12-01
- **PoC 状态**：Not yet public

## 描述

Apache HTTP Server是美国阿帕奇（Apache）软件基金会的一款开源网页服务器。该服务器具有快速、可靠且可通过简单的API进行扩充的特点。 Apache HTTP Server 2.2.12版本至2.2.21版本中的mod_proxy_ajp模块中存在漏洞，该漏洞源于程序将工作节点放置于经一个较长的请求处理时间检测的错误状态下。远程攻击者可通过发送超长请求利用该漏洞造成拒绝服务（工作者耗尽）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
