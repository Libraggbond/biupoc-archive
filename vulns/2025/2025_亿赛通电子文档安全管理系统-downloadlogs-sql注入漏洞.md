---
title: 亿赛通电子文档安全管理系统 DownLoadLogs SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2025-09-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JOneZ_8B3oYndZNbAUGe1PGxsAChCG-3QNIz_yfmYmoy9vrJCs5Yyu8cJo4OetQb_4qLHlmcI4lucc7nbjQw0HoyZ-NgODE3Z4-nn1u7wNJquRHgVSywIy9sSTG4EO8
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FLogDownLoadService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1825823508534566913
- https://www.yingjikeji.cn/sys-nd/631.html
- https://wlaq.njau.edu.cn/info/1250/2240.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25582
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSecretKeyService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2741631.html
- https://blog.csdn.net/hackzkaq/article/details/133923151
- https://caidaome.com/?post=717
---

# 亿赛通电子文档安全管理系统 DownLoadLogs SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JOneZ_8B3oYndZNbAUGe1PGxsAChCG-3QNIz_yfmYmoy9vrJCs5Yyu8cJo4OetQb_4qLHlmcI4lucc7nbjQw0HoyZ-NgODE3Z4-nn1u7wNJquRHgVSywIy9sSTG4EO8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2025-09-08
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统 DownLoadLogs SQL注入漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FLogDownLoadService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1825823508534566913
- https://www.yingjikeji.cn/sys-nd/631.html
- https://wlaq.njau.edu.cn/info/1250/2240.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25582
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSecretKeyService%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2741631.html
- https://blog.csdn.net/hackzkaq/article/details/133923151
- https://caidaome.com/?post=717
