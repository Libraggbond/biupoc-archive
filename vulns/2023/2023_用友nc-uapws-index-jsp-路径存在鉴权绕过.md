---
title: 用友NC /uapws/index.jsp 路径存在鉴权绕过
cve: ''
severity: 高危
type: 鉴权绕过
vendor: 用友
product: 用友NC
published: '2023-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tHkwXfqcn7GRkVYWjgrDDlA4R3LrgjhBtDDegl16HFm1njWQCe6UGyXMGtgPUMAdWzNQ9r29Gmlt70hcAmSkdrJfHIN-2NFXaVXD3BI
references:
- https://www.cnblogs.com/pursue-security/p/17685126.html
- https://zone.huoxian.cn/d/194-nc
- https://www.cnblogs.com/pa0fu/p/18269365
- https://github.com/j2ekim/YonyouNC_Tip
- https://cn-sec.com/archives/2431481.html
- https://www.ddpoc.com/DVB-2023-5455.html
---

# 用友NC /uapws/index.jsp 路径存在鉴权绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tHkwXfqcn7GRkVYWjgrDDlA4R3LrgjhBtDDegl16HFm1njWQCe6UGyXMGtgPUMAdWzNQ9r29Gmlt70hcAmSkdrJfHIN-2NFXaVXD3BI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：用友NC
- **收录日期**：2023-05-15
- **PoC 状态**：Not yet public

## 描述

当用友NC uapws后台可以访问时，输入任意密码，修改响应Body即可绕过前端访问限制，进一步获取敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pursue-security/p/17685126.html
- https://zone.huoxian.cn/d/194-nc
- https://www.cnblogs.com/pa0fu/p/18269365
- https://github.com/j2ekim/YonyouNC_Tip
- https://cn-sec.com/archives/2431481.html
- https://www.ddpoc.com/DVB-2023-5455.html
