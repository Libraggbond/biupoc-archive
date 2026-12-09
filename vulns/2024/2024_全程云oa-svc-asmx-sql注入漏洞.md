---
title: 全程云OA svc.asmx SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: 全程云OA
published: '2024-07-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZkjZMBDsQs-tVXk0dEQsQyEwnKHwvDKrXIK-lwdxsN1NcGBywJghD7--w_4eyapNd7l1R7bBU7Cnf5jw5q0O
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA-svc.asmxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2021-2832.html
- https://cn-sec.com/archives/2373418.html
- https://blog.csdn.net/weixin_43567873/article/details/137461620
---

# 全程云OA svc.asmx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZkjZMBDsQs-tVXk0dEQsQyEwnKHwvDKrXIK-lwdxsN1NcGBywJghD7--w_4eyapNd7l1R7bBU7Cnf5jw5q0O) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：全程云OA
- **收录日期**：2024-07-25
- **PoC 状态**：Not yet public

## 描述

全程云OA中存在SQL注入漏洞，此漏洞是由于未充分验证用户输入svc.asmx的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA-svc.asmxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2021-2832.html
- https://cn-sec.com/archives/2373418.html
- https://blog.csdn.net/weixin_43567873/article/details/137461620
