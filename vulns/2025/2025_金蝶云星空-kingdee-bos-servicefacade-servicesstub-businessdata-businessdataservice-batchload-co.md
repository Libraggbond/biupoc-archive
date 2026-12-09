---
title: 金蝶云星空 /kingdee.BOS.ServiceFacade.ServicesStub.BusinessData.BusinessDataService.BatchLoad.common.kdsvc 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行,HW-2025
vendor: 金蝶
product: 金蝶云星空
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/leoET4SC-IbN8x69pgDvbbNxkQrzLAZ2bRH3FBMV-MUkzpnjbIm-9VGT7HzkI2WuLKs8EqQ4lZo19fKQNWuz6GQfXGbrfF1e7sqtn53YCevVyyXvemtGjxA7BOvUZryPkUBPjE5aJF97wM-DUdqNOdTAcZ6v6UL3ot5rzfPPJEl1HKy1Nx3s
references:
- https://nosec.org/m/share/5895.html
- https://cn-sec.com/archives/4255748.html
- https://www.wlaqsys.com/archives/13067
- https://www.wlaqsys.com/archives/13075
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
---

# 金蝶云星空 /kingdee.BOS.ServiceFacade.ServicesStub.BusinessData.BusinessDataService.BatchLoad.common.kdsvc 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/leoET4SC-IbN8x69pgDvbbNxkQrzLAZ2bRH3FBMV-MUkzpnjbIm-9VGT7HzkI2WuLKs8EqQ4lZo19fKQNWuz6GQfXGbrfF1e7sqtn53YCevVyyXvemtGjxA7BOvUZryPkUBPjE5aJF97wM-DUdqNOdTAcZ6v6UL3ot5rzfPPJEl1HKy1Nx3s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行,HW-2025
- **影响产品**：金蝶云星空
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

金蝶云星空是一款由金蝶软件（中国）有限公司开发的企业管理云平台，提供财务、供应链、生产制造等多领域的数字化解决方案。其 BusinessDataService.BatchLoad.common.kdsvc 接口存在远程代码执行漏洞，攻击者可以通过该漏洞在目标系统上执行任意代码，从而完全控制系统，导致严重的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5895.html
- https://cn-sec.com/archives/4255748.html
- https://www.wlaqsys.com/archives/13067
- https://www.wlaqsys.com/archives/13075
- https://deded.de/upload/hw%E6%BC%8F%E6%B4%9E%EF%BC%88%E7%9C%9F%EF%BC%89by%20AdySec_%E5%89%AF%E6%9C%AC%20(1).xlsx
