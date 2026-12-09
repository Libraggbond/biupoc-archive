---
title: 九思OA OfficeServer存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 九思
product: 九思OA
published: '2025-06-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CPliPi87TD3RVyhCWu7od-URc2m291mc2b_610SIcNMnWkLFsbPjP4-w0VvASDQCN6sedmd02ED4PavWM5haMb1W7XEg
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E7%B3%BB%E7%BB%9FworkflowSync.getUserStatusByRole.dwr%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/2529836.html
- https://cn-sec.com/archives/3478927.html
- https://www.ddpoc.com/DVB-2024-6107.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E7%B3%BB%E7%BB%9FworkflowSync.getUserStatusByRole.dwr%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.secevery.com/toBugInfo?id=1861030800516759554
- https://blog.csdn.net/weixin_43567873/article/details/136503440
- https://github.com/szjr123/JiusiOAExploitTool
---

# 九思OA OfficeServer存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CPliPi87TD3RVyhCWu7od-URc2m291mc2b_610SIcNMnWkLFsbPjP4-w0VvASDQCN6sedmd02ED4PavWM5haMb1W7XEg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：九思OA
- **收录日期**：2025-06-03
- **PoC 状态**：Not yet public

## 描述

九思OA 存在SQL注入漏洞，攻击者可利用此漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E7%B3%BB%E7%BB%9FworkflowSync.getUserStatusByRole.dwr%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://cn-sec.com/archives/2529836.html
- https://cn-sec.com/archives/3478927.html
- https://www.ddpoc.com/DVB-2024-6107.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E7%B3%BB%E7%BB%9FworkflowSync.getUserStatusByRole.dwr%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.secevery.com/toBugInfo?id=1861030800516759554
- https://blog.csdn.net/weixin_43567873/article/details/136503440
- https://github.com/szjr123/JiusiOAExploitTool
