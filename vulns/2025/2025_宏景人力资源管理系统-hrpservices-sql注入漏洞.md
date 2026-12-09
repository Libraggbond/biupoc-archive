---
title: 宏景人力资源管理系统 HrpServices SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: HrpServices
published: '2025-06-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DlOCcwg0xd6dvmH3XCOwNMgAPVIOX9xG9_y5KXW_9clyKkPjLUG4vS5lDJoHncgrMxIGkbZLs66cTVdZjxVNaNXYCs4IOxYXaG80Vh-V_34zNx2vgw
references:
- https://mrxn.net/jswz/hjsoft-HrpService-sqli.html
- https://www.secevery.com/toBugInfo?id=1931981890351054850
- https://download.sangfor.com.cn/a2b804757c2945f4964704dffd382ef8.pdf
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getSdutyTree%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/techblog/detail/89
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08629
- https://blog.csdn.net/qq_40550150/article/details/137384668
- https://avd.aliyun.com/detail?id=AVD-2025-1793842
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://www.secrss.com/articles/54590
- https://ddpoc.com/DVB-2024-7812.html
- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
---

# 宏景人力资源管理系统 HrpServices SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DlOCcwg0xd6dvmH3XCOwNMgAPVIOX9xG9_y5KXW_9clyKkPjLUG4vS5lDJoHncgrMxIGkbZLs66cTVdZjxVNaNXYCs4IOxYXaG80Vh-V_34zNx2vgw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：HrpServices
- **收录日期**：2025-06-09
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hjsoft-HrpService-sqli.html
- https://www.secevery.com/toBugInfo?id=1931981890351054850
- https://download.sangfor.com.cn/a2b804757c2945f4964704dffd382ef8.pdf
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%AE%8F%E6%99%AFOA/%E5%AE%8F%E6%99%AFeHR%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getSdutyTree%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/techblog/detail/89
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08629
- https://blog.csdn.net/qq_40550150/article/details/137384668
- https://avd.aliyun.com/detail?id=AVD-2025-1793842
- https://www.cnblogs.com/pursue-security/p/17704093.html
- https://www.secrss.com/articles/54590
- https://ddpoc.com/DVB-2024-7812.html
- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
