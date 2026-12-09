---
title: 新开普掌上校园服务管理平台/api/v3/login任意命令执行
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: 新开普掌上校园服务管理平台
published: '2023-10-10 17:01:16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2pzKGv-okrFJ0enD_bnAI7jFnR1v1tVyftVMXe3ZKiDKOMsiM1Rb0Q1gO9TZAVa56OHUQmgUIXgeuQkkhcP6aGlqTBCwkInCyaZfh41OYjALY3ea9SIx-QSPoRWiRcEFzQ
references:
- https://github.com/admin772/POC/blob/main/%E6%96%B0%E5%BC%80%E6%99%AE%E6%8E%8C%E4%B8%8A%E6%A0%A1%E5%9B%AD%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E6%96%B0%E5%BC%80%E6%99%AE%E6%8E%8C%E4%B8%8A%E6%A0%A1%E5%9B%AD%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C.md
- https://cn-sec.com/archives/2247856.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%96%B0%E5%BC%80%E6%99%AE-%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-service.action-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://wlaq.sdws.edu.cn/2024/0117/c2095a55140/pagem.htm
- https://github.com/luck-ying/Library-POC/blob/master/2023HW/2023.8.15/%E6%96%B0%E5%BC%80%E6%99%AE%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://cn-sec.com/archives/2254476.html
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://ddpoc.com/DVB-2024-7929.html
- https://jiwo.org/ken/detail.php?id=3329
---

# 新开普掌上校园服务管理平台/api/v3/login任意命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2pzKGv-okrFJ0enD_bnAI7jFnR1v1tVyftVMXe3ZKiDKOMsiM1Rb0Q1gO9TZAVa56OHUQmgUIXgeuQkkhcP6aGlqTBCwkInCyaZfh41OYjALY3ea9SIx-QSPoRWiRcEFzQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：新开普掌上校园服务管理平台
- **收录日期**：2023-10-10 17:01:16
- **PoC 状态**：Not yet public

## 描述

fastjsonrce，可执行任意命令

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/admin772/POC/blob/main/%E6%96%B0%E5%BC%80%E6%99%AE%E6%8E%8C%E4%B8%8A%E6%A0%A1%E5%9B%AD%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E6%96%B0%E5%BC%80%E6%99%AE%E6%8E%8C%E4%B8%8A%E6%A0%A1%E5%9B%AD%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C.md
- https://cn-sec.com/archives/2247856.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E6%96%B0%E5%BC%80%E6%99%AE-%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0-service.action-%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://wlaq.sdws.edu.cn/2024/0117/c2095a55140/pagem.htm
- https://github.com/luck-ying/Library-POC/blob/master/2023HW/2023.8.15/%E6%96%B0%E5%BC%80%E6%99%AE%E5%89%8D%E7%BD%AE%E6%9C%8D%E5%8A%A1%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0service.action%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.py
- https://cn-sec.com/archives/2254476.html
- https://www.sxcast.edu.cn/uploadfile/ueditor/file/202510/1761869308d5a4ea.pdf
- https://ddpoc.com/DVB-2024-7929.html
- https://jiwo.org/ken/detail.php?id=3329
