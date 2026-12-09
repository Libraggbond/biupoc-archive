---
title: 宝兰德-BESAppServer 反序列化致远程代码执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: 宝兰德BESAppServer
published: '2024-11-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z75q4K8mZ6Zr5H_Ft7M11qnpucz3bW19YhcqkssWg-Q-MLnBIlxWLpeGQSr_6gvidu-NCNFCu-rCLLjHLb1sKV3I0B3YAwndHzRUh3CBNp3w9OYhxqxs1e0
references:
- https://stack.chaitin.com/vuldb/detail/c5f43310-a83f-41aa-8f86-fbc7b8e3c4e8
- https://www.secevery.com/toBugInfo?id=1858411046027182081
- https://xxhzx.web.hebust.edu.cn/wlaq/934dc3f0d397424996692a1d66c8f4a3.htm
- https://x.threatbook.com/v5/article?threatInfoID=147917
- https://cn-sec.com/archives/3404664.html
- http://www.nic.bjchyedu.cn/xxaq/aqtg/202411/t20241120_106132.html
- https://rivers.chaitin.cn/vuldb/c5f43310-a83f-41aa-8f86-fbc7b8e3c4e8
- https://stack.chaitin.com/vuldb/detail/1713dfdd-3f0d-44df-9024-f448cc38a5d1
---

# 宝兰德-BESAppServer 反序列化致远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z75q4K8mZ6Zr5H_Ft7M11qnpucz3bW19YhcqkssWg-Q-MLnBIlxWLpeGQSr_6gvidu-NCNFCu-rCLLjHLb1sKV3I0B3YAwndHzRUh3CBNp3w9OYhxqxs1e0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：宝兰德BESAppServer
- **收录日期**：2024-11-18
- **PoC 状态**：Not yet public

## 描述

由于宝兰德 BESAppServer 对于通过 TCP 协议传入的数据过滤不严格，允许未经授权的攻击者使用 TCP 协议向服务器发送特制的请求，可以利用反序列化漏洞在未经授权的情况下远程执行任意代码或控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/c5f43310-a83f-41aa-8f86-fbc7b8e3c4e8
- https://www.secevery.com/toBugInfo?id=1858411046027182081
- https://xxhzx.web.hebust.edu.cn/wlaq/934dc3f0d397424996692a1d66c8f4a3.htm
- https://x.threatbook.com/v5/article?threatInfoID=147917
- https://cn-sec.com/archives/3404664.html
- http://www.nic.bjchyedu.cn/xxaq/aqtg/202411/t20241120_106132.html
- https://rivers.chaitin.cn/vuldb/c5f43310-a83f-41aa-8f86-fbc7b8e3c4e8
- https://stack.chaitin.com/vuldb/detail/1713dfdd-3f0d-44df-9024-f448cc38a5d1
