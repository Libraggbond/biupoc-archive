---
title: 科荣AIO管理系统 /ReportServlet getFileList 目录遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: ''
product: 科荣AIO管理系统
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/J6VMjUmJLK3IUBs5b3ive4_4szF9ZB1lIh-BCyqH6QP4z7Q_oZPgJgxoVzdm4-ToIlSA4p_Ria9VATqqVvj4dWSYlO04L_JkJQcOeTDcusffQYfxILWD_0tSS4tN6w
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%91%E8%8D%A3AIO/%E7%A7%91%E8%8D%A3%20AIO%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5802.html
- https://zone.ci/vulns/msec/307847.html
- https://blog.csdn.net/fushuang333/article/details/135320903
- https://cn-sec.com/archives/2338524.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 科荣AIO管理系统 /ReportServlet getFileList 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/J6VMjUmJLK3IUBs5b3ive4_4szF9ZB1lIh-BCyqH6QP4z7Q_oZPgJgxoVzdm4-ToIlSA4p_Ria9VATqqVvj4dWSYlO04L_JkJQcOeTDcusffQYfxILWD_0tSS4tN6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：科荣AIO管理系统
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

Koron AIO是一款企业级综合管理系统，提供办公自动化、业务流程管理、数据统计分析等功能。Koron AIO Management System /ReportServlet 接口存在目录遍历漏洞，攻击者可通过path参数遍历服务器目录结构，获取敏感文件列表。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%91%E8%8D%A3AIO/%E7%A7%91%E8%8D%A3%20AIO%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0-%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-5802.html
- https://zone.ci/vulns/msec/307847.html
- https://blog.csdn.net/fushuang333/article/details/135320903
- https://cn-sec.com/archives/2338524.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
