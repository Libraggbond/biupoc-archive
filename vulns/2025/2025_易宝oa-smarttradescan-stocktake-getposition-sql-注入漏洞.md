---
title: 易宝OA /SmartTradeScan/StockTake/getPosition SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI,HW-2025
vendor: 易宝
product: 易宝OA
published: '2025-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WRdVk2K5QXRjxy1iVu0xqGcsGmSOAXjYBbc31hz30YKhF_8soXaRqGG-1NFqRUoguNUOykBTv79xt0MpsLTubVshLnJhTfxQ22aI4mVJJ5oep2AqgUWpiaTO
references:
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/2640670.html
- https://blog.csdn.net/weixin_43567873/article/details/137506931
- https://cn-sec.com/archives/3318474.html
- https://cn-sec.com/archives/3398275.html
- https://cn-sec.com/archives/2636820.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%93%E5%AE%9DOA/%E6%98%93%E5%AE%9DOA-ExecuteSqlForDataSet%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 易宝OA /SmartTradeScan/StockTake/getPosition SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WRdVk2K5QXRjxy1iVu0xqGcsGmSOAXjYBbc31hz30YKhF_8soXaRqGG-1NFqRUoguNUOykBTv79xt0MpsLTubVshLnJhTfxQ22aI4mVJJ5oep2AqgUWpiaTO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI,HW-2025
- **影响产品**：易宝OA
- **收录日期**：2025-07-03
- **PoC 状态**：Not yet public

## 描述

易宝OA是一款广泛应用于企业管理的办公自动化系统，提供高效的工作流管理和数据处理功能。在 /SmartTradeScan/StockTake/getPosition 接口中存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，未经授权地访问或操作数据库中的敏感数据，可能导致数据泄露或篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/2640670.html
- https://blog.csdn.net/weixin_43567873/article/details/137506931
- https://cn-sec.com/archives/3318474.html
- https://cn-sec.com/archives/3398275.html
- https://cn-sec.com/archives/2636820.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%93%E5%AE%9DOA/%E6%98%93%E5%AE%9DOA-ExecuteSqlForDataSet%E6%8E%A5%E5%8F%A3%E5%A4%84%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
