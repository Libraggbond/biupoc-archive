---
title: 宏景人力资源管理系统 HrInfoservice XXE实体注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: 宏景
product: 宏景人力资源管理系统
published: '2025-06-12 17:27:53'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sNhPuMyFx4tyxLwFSjsGfytkHz4OQzV9D9cfyZ1v4M8iENaVXXCSywYfSgRAyW2fssk6vloaM6r7944C8cEh87ua0D-ahirZTZIA4o4n966u7a7c_0JLd60CKOin
references:
- https://blog.csdn.net/qq_44905116/article/details/135862001
- https://www.ddpoc.com/DVB-2023-5108.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08629
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3LoadOtherTreeServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail?id=d9dbe920-46b9-47eb-91b2-a10892a250ea
---

# 宏景人力资源管理系统 HrInfoservice XXE实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sNhPuMyFx4tyxLwFSjsGfytkHz4OQzV9D9cfyZ1v4M8iENaVXXCSywYfSgRAyW2fssk6vloaM6r7944C8cEh87ua0D-ahirZTZIA4o4n966u7a7c_0JLd60CKOin) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：宏景人力资源管理系统
- **收录日期**：2025-06-12 17:27:53
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_44905116/article/details/135862001
- https://www.ddpoc.com/DVB-2023-5108.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08629
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3LoadOtherTreeServlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/vuldb/detail?id=d9dbe920-46b9-47eb-91b2-a10892a250ea
