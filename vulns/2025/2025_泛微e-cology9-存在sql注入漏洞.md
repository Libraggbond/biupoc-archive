---
title: 泛微E-cology9 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-cology9
published: '2025-06-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dAvLZMaNyZPw7gs2ijSe-FPXCKROldvf98TsTXY0cxRdkrWHBNH8B82t6yFW-OQTUao0GGQ9ZfN5vAdMgMXu8g
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E6%8E%A5%E5%8F%A3WorkPlanService%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18112).md
- https://cloud.tencent.com/developer/article/2437209
- https://blog.csdn.net/weixin_53009585/article/details/140765849
- https://zhuanlan.zhihu.com/p/625931869
- https://www.cnblogs.com/pursue-security/p/17677330.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3FileDownloadLocation%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/52198
- https://cloud.tencent.com/developer/article/2443506
- https://it.shanghaitech.edu.cn/2023/0504/c8406a1077180/page.htm
- https://www.aqtd.com/nd.jsp?id=3407
- https://blog.csdn.net/qq_50854662/article/details/129661544
- https://github.com/izzz0/E-Cology9.0-SQL-POC
---

# 泛微E-cology9 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dAvLZMaNyZPw7gs2ijSe-FPXCKROldvf98TsTXY0cxRdkrWHBNH8B82t6yFW-OQTUao0GGQ9ZfN5vAdMgMXu8g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-cology9
- **收录日期**：2025-06-19
- **PoC 状态**：Not yet public

## 描述

泛微E-cology9 存在SQL注入漏洞，攻击者可通过SQL注入漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E6%8E%A5%E5%8F%A3WorkPlanService%E5%89%8D%E5%8F%B0SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18112).md
- https://cloud.tencent.com/developer/article/2437209
- https://blog.csdn.net/weixin_53009585/article/details/140765849
- https://zhuanlan.zhihu.com/p/625931869
- https://www.cnblogs.com/pursue-security/p/17677330.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3FileDownloadLocation%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secrss.com/articles/52198
- https://cloud.tencent.com/developer/article/2443506
- https://it.shanghaitech.edu.cn/2023/0504/c8406a1077180/page.htm
- https://www.aqtd.com/nd.jsp?id=3407
- https://blog.csdn.net/qq_50854662/article/details/129661544
- https://github.com/izzz0/E-Cology9.0-SQL-POC
