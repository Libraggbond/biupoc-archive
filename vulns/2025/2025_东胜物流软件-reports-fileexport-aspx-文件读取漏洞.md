---
title: 东胜物流软件 /Reports/FileExport.aspx 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2025
vendor: 东胜
product: 东胜物流软件
published: '2025-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X1D3FIJOMJfTbHcK6uDfFYVMZXdFRVUydHN3s9KUCg0R1q3_YkYSYHYcXd9PgDrTbYpQuCo1-iLWYmVrDvUXz_iRLjZ2HttGB2wW0DqBFiTxktg97SU
references:
- https://www.gm7.org/archives/28249
- https://cn-sec.com/archives/4890736.html
- https://ddpoc.com/DVB-2025-9698.html
- https://github.com/LJY00008888/-POC/tree/main/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6%20FileExport.aspx%20%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://nosec.org/m/share/5900.html
- https://www.wlaqsys.com/archives/12128
- https://cn-sec.com/archives/tag/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6
- https://zone.ci/e/tags/?tagname=fileexport.aspx
---

# 东胜物流软件 /Reports/FileExport.aspx 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X1D3FIJOMJfTbHcK6uDfFYVMZXdFRVUydHN3s9KUCg0R1q3_YkYSYHYcXd9PgDrTbYpQuCo1-iLWYmVrDvUXz_iRLjZ2HttGB2wW0DqBFiTxktg97SU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：东胜物流软件
- **收录日期**：2025-07-19
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是一款用于物流管理的系统，提供高效的物流操作和数据管理功能。该漏洞存在于&nbsp;/Reports/FileExport.aspx&nbsp;接口中，攻击者可通过操纵参数构造恶意路径，利用​​路径遍历技术​​访问服务器上的任意文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/28249
- https://cn-sec.com/archives/4890736.html
- https://ddpoc.com/DVB-2025-9698.html
- https://github.com/LJY00008888/-POC/tree/main/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6%20FileExport.aspx%20%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://nosec.org/m/share/5900.html
- https://www.wlaqsys.com/archives/12128
- https://cn-sec.com/archives/tag/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6
- https://zone.ci/e/tags/?tagname=fileexport.aspx
