---
title: 海康威视综合安防系统 detection接口 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 海康威视
product: 海康威视综合安防系统
published: '2024-04-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4ID7CvhDTPEMUVX4_6rdYhytFxZGKhFWh3VsqWD4HdoCjxrl5mIqqYHlbIA6I7c0yKvBw4QAxQZnDO27loqN5bg89HwpWfZ7g5V2tjsC9UniXVHXq-mTWcm4lYABYPNsuD8
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%B3%BB%E7%BB%9Fdetection%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- https://blog.csdn.net/weixin_39997829/article/details/134465140
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%89%8D%E5%8F%B0RCE.md
- https://www.lmboke.com/archives/hai-kang-wei-shi-zong-he-an-fang-guan-li-ping-tai-ren-yi-wen-jian-du-qu-lou-dong
- http://www.wwlib.cn/index.php/artread/artid/12100.html
- https://cn-sec.com/archives/3010633.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%B3%BB%E7%BB%9FkeepAlive%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# 海康威视综合安防系统 detection接口 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4ID7CvhDTPEMUVX4_6rdYhytFxZGKhFWh3VsqWD4HdoCjxrl5mIqqYHlbIA6I7c0yKvBw4QAxQZnDO27loqN5bg89HwpWfZ7g5V2tjsC9UniXVHXq-mTWcm4lYABYPNsuD8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：海康威视综合安防系统
- **收录日期**：2024-04-29
- **PoC 状态**：Not yet public

## 描述

海康威视综合安防系统的 /center/api/installation/detection 接口存在远程代码执行漏洞。攻击者可以通过构造特定的POST请求，在machines.id字段中注入恶意代码，从而在服务器上执行任意命令。该漏洞的存在使得未经授权的远程攻击者可以完全控制受影响的系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%B3%BB%E7%BB%9Fdetection%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8RCE%E6%BC%8F%E6%B4%9E.md
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2025-01/
- https://blog.csdn.net/weixin_39997829/article/details/134465140
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%89%8D%E5%8F%B0RCE.md
- https://www.lmboke.com/archives/hai-kang-wei-shi-zong-he-an-fang-guan-li-ping-tai-ren-yi-wen-jian-du-qu-lou-dong
- http://www.wwlib.cn/index.php/artread/artid/12100.html
- https://cn-sec.com/archives/3010633.html
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%B3%BB%E7%BB%9FkeepAlive%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
