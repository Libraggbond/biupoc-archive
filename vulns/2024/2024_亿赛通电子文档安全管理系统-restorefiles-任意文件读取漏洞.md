---
title: 亿赛通电子文档安全管理系统 RestoreFiles 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/joxksph5tcPyWSFNfFPGEJ5ztZSN6u7IoVSuTaPyA3eS0AZUkvhWffwL4P0O1USLXgP1LxRxf3z7iwauZ9l8XJZcV047xljm_mdI2oY2sjapAYTm-jYnPYCZjC5WhUQNi7ESUkAxNnU
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FRestoreFiles%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/zkaqlaoniao/article/details/135262103
- https://github.com/zan8in/pocwiki/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fdump%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://y4tacker.github.io/2023/12/13/year/2023/12/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%B5%85%E6%9E%90/
- https://www.secevery.com/toBugInfo?id=1793526573232713730
- https://www.ddpoc.com/DVB-2024-6926.html
- https://www.cnblogs.com/fuchangjiang/p/17718451.html
- https://x.threatbook.com/v5/article?threatInfoID=98700
- https://www.ihonker.com/thread-32698-1-1.html
- https://cn-sec.com/archives/2870022.html
- https://github.com/CRlife/YisaiExploitGUI
---

# 亿赛通电子文档安全管理系统 RestoreFiles 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/joxksph5tcPyWSFNfFPGEJ5ztZSN6u7IoVSuTaPyA3eS0AZUkvhWffwL4P0O1USLXgP1LxRxf3z7iwauZ9l8XJZcV047xljm_mdI2oY2sjapAYTm-jYnPYCZjC5WhUQNi7ESUkAxNnU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统RestoreFiles任意文件读取

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FRestoreFiles%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/zkaqlaoniao/article/details/135262103
- https://github.com/zan8in/pocwiki/blob/main/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fdump%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://y4tacker.github.io/2023/12/13/year/2023/12/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%B5%85%E6%9E%90/
- https://www.secevery.com/toBugInfo?id=1793526573232713730
- https://www.ddpoc.com/DVB-2024-6926.html
- https://www.cnblogs.com/fuchangjiang/p/17718451.html
- https://x.threatbook.com/v5/article?threatInfoID=98700
- https://www.ihonker.com/thread-32698-1-1.html
- https://cn-sec.com/archives/2870022.html
- https://github.com/CRlife/YisaiExploitGUI
