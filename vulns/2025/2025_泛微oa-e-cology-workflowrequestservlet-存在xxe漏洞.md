---
title: 泛微OA E-Cology WorkflowRequestServlet 存在XXE漏洞
cve: ''
severity: 高危
type: XML注入
vendor: weaver
product: E-Cology
published: '2025-04-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HrR3e6Rx6n_-Mf1fiXKgyjoIMNY0hDhJiMPjXC1JhoX0lexZzFYRUhalpw_vkStuuAPjn1sXjS0ICYBOfWrfcDTtpVic75C1KeEAQvXXuFRKT1k
references:
- https://ddpoc.com/DVB-2025-9102.html
- https://avd.aliyun.com/detail?id=AVD-2023-1658131
- https://blog.csdn.net/weixin_48539059/article/details/140909942
- https://www.cnblogs.com/pursue-security/p/17677321.html
- https://jx-yanxin.com/h-nd-10.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ReceiveCCRequestByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/tool/detail?id=1198
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3deleteRequestInfoByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1899864.html
- https://mrxn.net/jswz/e-cology-ReceiveTodoRequestByXml-xmlToMap-XXE.html
---

# 泛微OA E-Cology WorkflowRequestServlet 存在XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HrR3e6Rx6n_-Mf1fiXKgyjoIMNY0hDhJiMPjXC1JhoX0lexZzFYRUhalpw_vkStuuAPjn1sXjS0ICYBOfWrfcDTtpVic75C1KeEAQvXXuFRKT1k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML注入
- **影响产品**：E-Cology
- **收录日期**：2025-04-23
- **PoC 状态**：Not yet public

## 描述

泛微OA E-Cology WorkflowRequestServlet存在XXE漏洞，攻击者可以利用该漏洞读取文件,列目录或者结合其他漏洞例如SSRF提升危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9102.html
- https://avd.aliyun.com/detail?id=AVD-2023-1658131
- https://blog.csdn.net/weixin_48539059/article/details/140909942
- https://www.cnblogs.com/pursue-security/p/17677321.html
- https://jx-yanxin.com/h-nd-10.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ReceiveCCRequestByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/tool/detail?id=1198
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3deleteRequestInfoByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/1899864.html
- https://mrxn.net/jswz/e-cology-ReceiveTodoRequestByXml-xmlToMap-XXE.html
