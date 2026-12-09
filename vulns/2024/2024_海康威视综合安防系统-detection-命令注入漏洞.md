---
title: 海康威视综合安防系统 detection 命令注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: 海康威视
product: 海康威视综合安防系统
published: '2024-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4Qy4DWa8vFD1-NOfWvjx8lPCYfkiJw3eO19QedJMbhlddp3rllqjK3AcDXQ2mH_9mZBqco5i8ZC_5l35dWk6jmuU7F3_ch7qCilV87vRqWtnlRPVouM
references:
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%89%8D%E5%8F%B0RCE.md
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%B3%BB%E7%BB%9Fdetection%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xiayu729100940/article/details/139810232
- http://www.wwlib.cn/index.php/artread/artid/12100.html
- https://github.com/MInggongK/Hikvision-
- https://github.com/zzxx191z/article/details/140742531
- https://zhuanlan.zhihu.com/p/639514473
- https://net.xju.edu.cn/info/1158/1512.htm
- https://www.lmboke.com/archives/hai-kang-wei-shi-zong-he-an-fang-guan-li-ping-tai-ren-yi-wen-jian-du-qu-lou-dong
- https://adm8n.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86isecure%20center%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/20210919/
---

# 海康威视综合安防系统 detection 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4Qy4DWa8vFD1-NOfWvjx8lPCYfkiJw3eO19QedJMbhlddp3rllqjK3AcDXQ2mH_9mZBqco5i8ZC_5l35dWk6jmuU7F3_ch7qCilV87vRqWtnlRPVouM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：海康威视综合安防系统
- **收录日期**：2024-07-24
- **PoC 状态**：Not yet public

## 描述

海康威视综合安防系统中存在命令注入漏洞，此漏洞是由于未充分验证用户输入detection的数据所导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%89%8D%E5%8F%B0RCE.md
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%B3%BB%E7%BB%9Fdetection%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xiayu729100940/article/details/139810232
- http://www.wwlib.cn/index.php/artread/artid/12100.html
- https://github.com/MInggongK/Hikvision-
- https://github.com/zzxx191z/article/details/140742531
- https://zhuanlan.zhihu.com/p/639514473
- https://net.xju.edu.cn/info/1158/1512.htm
- https://www.lmboke.com/archives/hai-kang-wei-shi-zong-he-an-fang-guan-li-ping-tai-ren-yi-wen-jian-du-qu-lou-dong
- https://adm8n.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86isecure%20center%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/20210919/
