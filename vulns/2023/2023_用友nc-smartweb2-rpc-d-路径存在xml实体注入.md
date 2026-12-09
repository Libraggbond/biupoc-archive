---
title: 用友NC /smartweb2.RPC.d 路径存在XML实体注入
cve: ''
severity: 高危
type: XXE
vendor: 用友
product: 用友NC
published: '2023-08-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Oea-8TiSka7-7fO5Acu7hCItUu9CQMGzdGthjdbrWEqGPpTu_9NbCS3IbjFAnPfgPeSnlTElpNfhhjlmWHaX6tnMMbPrc-iy2qaj4lvafuU
references:
- https://www.cnblogs.com/pursue-security/p/17775864.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC_CLOUD_smartweb2.RPC.d_XML%E5%A4%96%E9%83%A8%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5.md
- http://www.yxfzedu.com/article/4675
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://cloud.tencent.com/developer/article/2416087
- https://cn-sec.com/archives/2377758.html
- https://www.cnblogs.com/lovesaber157/p/18186678
- https://qkl.seebug.org/vuldb/ssvid-89958
- https://cn-sec.com/archives/2523557.html
---

# 用友NC /smartweb2.RPC.d 路径存在XML实体注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Oea-8TiSka7-7fO5Acu7hCItUu9CQMGzdGthjdbrWEqGPpTu_9NbCS3IbjFAnPfgPeSnlTElpNfhhjlmWHaX6tnMMbPrc-iy2qaj4lvafuU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：用友NC
- **收录日期**：2023-08-20
- **PoC 状态**：Not yet public

## 描述

用友Ufida /hrss/dorado/smartweb2.RPC.d?__rpc=true 页面 __xml 参数控制不严格导致攻击者可执行任意命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17775864.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC_CLOUD_smartweb2.RPC.d_XML%E5%A4%96%E9%83%A8%E5%AE%9E%E4%BD%93%E6%B3%A8%E5%85%A5.md
- http://www.yxfzedu.com/article/4675
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://cloud.tencent.com/developer/article/2416087
- https://cn-sec.com/archives/2377758.html
- https://www.cnblogs.com/lovesaber157/p/18186678
- https://qkl.seebug.org/vuldb/ssvid-89958
- https://cn-sec.com/archives/2523557.html
