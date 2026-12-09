---
title: 用友u9 cloud 存在文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: 用友
product: 用友U9
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xnO1oAF_Zg3iytIEQrjk2lHtGcH6ffLpnzVl1tbgYg_cFzozq5KA8lzq5HR0_oZ6AfvuE_9YD4FwCaGdYb-epV5s
references:
- https://blog.csdn.net/2301_77442655/article/details/140190886
- https://cn-sec.com/archives/2537731.html
- https://blog.csdn.net/qq_36334672/article/details/136449407
- https://www.cnblogs.com/0day-li/p/19007070
- https://www.cnblogs.com/ZyonSec/p/18984904
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU9-UMWebService.asmx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6313.html
- https://www.tutusec.com/843.html
---

# 用友u9 cloud 存在文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xnO1oAF_Zg3iytIEQrjk2lHtGcH6ffLpnzVl1tbgYg_cFzozq5KA8lzq5HR0_oZ6AfvuE_9YD4FwCaGdYb-epV5s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：用友U9
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

攻击者在未授权的情况下可以读取服务器上的敏感文件，从而获取配置、凭据或用户数据，导致信息泄露甚至进一步入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/2301_77442655/article/details/140190886
- https://cn-sec.com/archives/2537731.html
- https://blog.csdn.net/qq_36334672/article/details/136449407
- https://www.cnblogs.com/0day-li/p/19007070
- https://www.cnblogs.com/ZyonSec/p/18984904
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU9-UMWebService.asmx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6313.html
- https://www.tutusec.com/843.html
