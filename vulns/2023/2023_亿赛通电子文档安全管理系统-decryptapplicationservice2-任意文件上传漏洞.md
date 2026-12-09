---
title: 亿赛通电子文档安全管理系统 /DecryptApplicationService2 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 亿赛通
published: '2023-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TVJ5BCvpn1jteeL_5NLzSzcWompXXe6KQi1lIXLQ9REaYT3n6tDnruTy4ZWoBqkjtATDeJsHvHFXHgIiYvBl7_fgC7eBJdbASovsU-bG-POuuGArbRmeK-_0LrOKFOmmud9oBS--sF1xABeecxVL46XoHzeZkzkP
references:
- https://www.cnblogs.com/fuchangjiang/p/17718515.html
- https://cn-sec.com/archives/2870036.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9ADecryptApplicationService2%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FDecryptApplication%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-6613.html
- https://y4tacker.github.io/2023/12/13/year/2023/12/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%B5%85%E6%9E%90/
- https://blog.csdn.net/zkaqlaoniao/article/details/135262103
- https://xxzx.aku.edu.cn/info/1222/1767.htm
- https://www.aqtd.com/nd.jsp?id=5841
- https://avd.aliyun.com/detail?id=AVD-2024-1706412
---

# 亿赛通电子文档安全管理系统 /DecryptApplicationService2 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TVJ5BCvpn1jteeL_5NLzSzcWompXXe6KQi1lIXLQ9REaYT3n6tDnruTy4ZWoBqkjtATDeJsHvHFXHgIiYvBl7_fgC7eBJdbASovsU-bG-POuuGArbRmeK-_0LrOKFOmmud9oBS--sF1xABeecxVL46XoHzeZkzkP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：亿赛通
- **收录日期**：2023-08-09
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统 /DecryptApplicationService2 任意文件上传漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/fuchangjiang/p/17718515.html
- https://cn-sec.com/archives/2870036.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9ADecryptApplicationService2%E6%8E%A5%E5%8F%A3%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FDecryptApplication%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-6613.html
- https://y4tacker.github.io/2023/12/13/year/2023/12/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E6%B5%85%E6%9E%90/
- https://blog.csdn.net/zkaqlaoniao/article/details/135262103
- https://xxzx.aku.edu.cn/info/1222/1767.htm
- https://www.aqtd.com/nd.jsp?id=5841
- https://avd.aliyun.com/detail?id=AVD-2024-1706412
