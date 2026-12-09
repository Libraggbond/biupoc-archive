---
title: VMware Horizon 存在 Log4j 远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: vmware
product: VMware Horizon
published: '2024-02-26 18:21:10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F8ft2OcOrP6QA6nX7PVZGPScVB9pKGT7da-e3YLOUq6VGHbSBb2-jYd5lP7V2v9RwVaHEVr9DsbxGbeOx5VgGD5OaqD8j6-hhyYZHv9KMw
references:
- https://www.ddpoc.com/DVB-2021-3131.html
- https://sysin.org/blog/vmware-log4j2-vulnerability/
- https://www.venustech.com.cn/new_type/aqldfx/20211213/23318.html
- https://www.dinghui.org/vmware-apache-log4j2-patch.html
- https://blog.nsfocus.net/vmware-log4j2/
- https://zhuanlan.zhihu.com/p/445044920
- https://knowledge.broadcom.com/external/article/317588/vmware-response-to-cve202144228-and-cve2.html
- https://www.vmware.com/security/advisories/VMSA-2021-0028.html
- https://github.com/puzzlepeaches/Log4jHorizon
- https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-174a
- https://blogs.vmware.com/euc/2022/01/guidance-to-vmware-horizon-customers-regarding-log4j.html
- https://www.sprocketsecurity.com/blog/crossing-the-log4j-horizon-a-vulnerability-with-no-return
---

# VMware Horizon 存在 Log4j 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F8ft2OcOrP6QA6nX7PVZGPScVB9pKGT7da-e3YLOUq6VGHbSBb2-jYd5lP7V2v9RwVaHEVr9DsbxGbeOx5VgGD5OaqD8j6-hhyYZHv9KMw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：VMware Horizon
- **收录日期**：2024-02-26 18:21:10
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3131.html
- https://sysin.org/blog/vmware-log4j2-vulnerability/
- https://www.venustech.com.cn/new_type/aqldfx/20211213/23318.html
- https://www.dinghui.org/vmware-apache-log4j2-patch.html
- https://blog.nsfocus.net/vmware-log4j2/
- https://zhuanlan.zhihu.com/p/445044920
- https://knowledge.broadcom.com/external/article/317588/vmware-response-to-cve202144228-and-cve2.html
- https://www.vmware.com/security/advisories/VMSA-2021-0028.html
- https://github.com/puzzlepeaches/Log4jHorizon
- https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-174a
- https://blogs.vmware.com/euc/2022/01/guidance-to-vmware-horizon-customers-regarding-log4j.html
- https://www.sprocketsecurity.com/blog/crossing-the-log4j-horizon-a-vulnerability-with-no-return
