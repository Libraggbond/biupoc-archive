---
title: 仁和兴业（深圳）软件有限公司仁和云ERP purchaseOrdersaveOrderApplet.action存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: ''
published: '2026-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g-pwkuAFWn2MvdLp5_0bRaS_GSoLDrtEKEQUa4lT47VNxqvgFXeRfuzJ4Pdh-iWOG709xT_mco8AW29Wocizd72evf2V9fo3GekMuLkrhcEvyFAESYTQLom5VY5tGPHGTvdVaswA77JS_5BbkEdPqKVLCnd2aJ4PZWyb3bdG6hTKiP0UgRqoxSU
references:
- https://www.ddpoc.com/DVB-2026-11685.html
---

# 仁和兴业（深圳）软件有限公司仁和云ERP purchaseOrdersaveOrderApplet.action存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g-pwkuAFWn2MvdLp5_0bRaS_GSoLDrtEKEQUa4lT47VNxqvgFXeRfuzJ4Pdh-iWOG709xT_mco8AW29Wocizd72evf2V9fo3GekMuLkrhcEvyFAESYTQLom5VY5tGPHGTvdVaswA77JS_5BbkEdPqKVLCnd2aJ4PZWyb3bdG6hTKiP0UgRqoxSU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **收录日期**：2026-08-26
- **PoC 状态**：Not yet public

## 描述

Renhxy ERP（仁和云ERP）的 /purchaseOrdersaveOrderApplet.action 接口存在 Fastjson反序列化漏洞。攻击者可构造恶意 JNDI 链 payload（如 JdbcRowSetImpl）触发服务端 JNDI 查找，配合 JNDIExploit可进一步实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11685.html
