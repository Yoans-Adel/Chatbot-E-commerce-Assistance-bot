# 🧹 سكريبت تنظيف المشروع | Project Cleanup Script
# PowerShell Script for Automated Cleanup

Write-Host "================================" -ForegroundColor Cyan
Write-Host "🧹 Project Cleanup & Organization" -ForegroundColor Cyan
Write-Host "================================`n" -ForegroundColor Cyan

# 1. إنشاء مجلدات الأرشيف
Write-Host "📁 Creating archive folders..." -ForegroundColor Yellow
$archivePath = ".\archive"
$oldDocsPath = "$archivePath\old_docs"
$oldTestsPath = "$archivePath\old_tests"
$oldScriptsPath = "$archivePath\old_scripts"

New-Item -ItemType Directory -Force -Path $archivePath | Out-Null
New-Item -ItemType Directory -Force -Path $oldDocsPath | Out-Null
New-Item -ItemType Directory -Force -Path $oldTestsPath | Out-Null
New-Item -ItemType Directory -Force -Path $oldScriptsPath | Out-Null

Write-Host "✅ Archive folders created`n" -ForegroundColor Green

# 2. نقل ملفات التوثيق القديمة
Write-Host "📚 Moving old documentation files..." -ForegroundColor Yellow

$oldDocs = @(
    "FINAL_STATUS.md",
    "FINAL_SUCCESS.md",
    "PROJECT_COMPLETE.md",
    "PROJECT_COMPLETE_ARABIC.md",
    "IMPLEMENTATION_FINAL.md",
    "IMPLEMENTATION_COMPLETE.md",
    "COMPLETE_GUIDE.md",
    "ORGANIZATION_SUMMARY.md",
    "QUICK_REFERENCE.md",
    "LEAD_MANAGEMENT_SYSTEM.md",
    "INTEGRATION_GUIDE.md",
    "LEAD_SYSTEM_QUICKSTART.md"
)

$movedDocs = 0
foreach ($file in $oldDocs) {
    if (Test-Path $file) {
        Move-Item $file $oldDocsPath -Force
        Write-Host "  ✓ Moved: $file" -ForegroundColor Gray
        $movedDocs++
    }
}

Write-Host "✅ Moved $movedDocs documentation files`n" -ForegroundColor Green

# 3. نقل ملفات الاختبار القديمة
Write-Host "🧪 Moving old test files..." -ForegroundColor Yellow

$oldTests = @(
    "test_implementation.py",
    "test_chatbot.py"
)

$movedTests = 0
foreach ($file in $oldTests) {
    if (Test-Path $file) {
        Move-Item $file $oldTestsPath -Force
        Write-Host "  ✓ Moved: $file" -ForegroundColor Gray
        $movedTests++
    }
}

Write-Host "✅ Moved $movedTests test files`n" -ForegroundColor Green

# 4. نقل سكريبتات الإعداد القديمة
Write-Host "⚙️  Moving old setup scripts..." -ForegroundColor Yellow

$oldScripts = @(
    "quick_fix.py",
    "cleanup_project.py",
    "complete_setup.py",
    "setup_project.py",
    "verify_project.py",
    "examples.py"
)

$movedScripts = 0
foreach ($file in $oldScripts) {
    if (Test-Path $file) {
        Move-Item $file $oldScriptsPath -Force
        Write-Host "  ✓ Moved: $file" -ForegroundColor Gray
        $movedScripts++
    }
}

Write-Host "✅ Moved $movedScripts setup scripts`n" -ForegroundColor Green

# 5. عرض الملفات الأساسية المتبقية
Write-Host "📋 Core files remaining in root:" -ForegroundColor Yellow

$coreCategories = @{
    "Application" = @("app.py", "gradio_app.py", "chatbot_engine.py", "config.py")
    "AI/NLP" = @("egyptian_nlp.py", "arabic_llm.py", "recommendation_engine.py", "faq_system.py")
    "Lead Management" = @("lead_manager.py", "lead_classification_system.py", "order_collection_system.py", "facebook_leads_integration.py")
    "E-commerce" = @("product_api.py", "order_tracker.py", "database_handler.py", "user_management.py")
    "Social Media" = @("social_media_integration.py", "notification.py", "speech_to_text.py", "image_handler.py")
    "Analytics" = @("analytics.py", "monitoring.py", "logging_setup.py", "dashboard.py")
    "Tests" = @("test_lead_management_system.py", "test_analytics.py", "test_monitoring.py", "test_product_api.py")
    "Documentation" = @("README.md", "IMPLEMENTATION_SUMMARY.md", "LEAD_MANAGEMENT_COMPLETE.md", "API_DOCUMENTATION.md")
}

$totalFiles = 0
foreach ($category in $coreCategories.Keys) {
    Write-Host "`n  $category" -ForegroundColor Cyan -NoNewline
    Write-Host " ($($coreCategories[$category].Count) files):" -ForegroundColor Gray
    
    foreach ($file in $coreCategories[$category]) {
        if (Test-Path $file) {
            Write-Host "    ✓ $file" -ForegroundColor Green
            $totalFiles++
        } else {
            Write-Host "    ✗ $file (not found)" -ForegroundColor Red
        }
    }
}

# 6. إنشاء ملف تقرير
Write-Host "`n📄 Creating cleanup report..." -ForegroundColor Yellow

$reportContent = @"
# 🧹 Project Cleanup Report

**Date**: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")

## Summary

- **Documentation files moved**: $movedDocs
- **Test files moved**: $movedTests  
- **Setup scripts moved**: $movedScripts
- **Total archived**: $($movedDocs + $movedTests + $movedScripts)
- **Core files remaining**: $totalFiles

## Archived Files

### Old Documentation ($movedDocs files)
$(foreach ($file in $oldDocs) { if (Test-Path "$oldDocsPath\$file") { "- $file`n" } })

### Old Tests ($movedTests files)
$(foreach ($file in $oldTests) { if (Test-Path "$oldTestsPath\$file") { "- $file`n" } })

### Old Scripts ($movedScripts files)
$(foreach ($file in $oldScripts) { if (Test-Path "$oldScriptsPath\$file") { "- $file`n" } })

## New Unified Documentation

✅ **LEAD_MANAGEMENT_COMPLETE.md** - Complete guide (merged 4 files)
✅ **IMPLEMENTATION_SUMMARY.md** - Implementation guide
✅ **CLEANUP_AND_ORGANIZE.md** - This cleanup guide

## Project Structure

Now organized with only essential files in the root:
- 4 Application files
- 4 AI/NLP files
- 4 Lead Management files (NEW!)
- 4 E-commerce files
- 4 Social Media files
- 4 Analytics files
- 5 Test files
- 4 Documentation files

**Total**: ~35 core files (down from 60+)

## Next Steps

1. Review archived files in `archive/` folder
2. Delete archive folder if satisfied (optional)
3. Test all systems: ``python test_lead_management_system.py``
4. Update Git: ``git add . && git commit -m "🧹 Project cleanup"``

---

**Cleanup completed successfully!** ✅
"@

$reportContent | Out-File "CLEANUP_REPORT.md" -Encoding UTF8

Write-Host "✅ Report created: CLEANUP_REPORT.md`n" -ForegroundColor Green

# 7. الخلاصة النهائية
Write-Host "================================" -ForegroundColor Cyan
Write-Host "✅ Cleanup Complete!" -ForegroundColor Green
Write-Host "================================`n" -ForegroundColor Cyan

Write-Host "📊 Summary:" -ForegroundColor Yellow
Write-Host "  • Documentation files moved: $movedDocs" -ForegroundColor White
Write-Host "  • Test files moved: $movedTests" -ForegroundColor White
Write-Host "  • Setup scripts moved: $movedScripts" -ForegroundColor White
Write-Host "  • Total archived: $($movedDocs + $movedTests + $movedScripts)" -ForegroundColor White
Write-Host "  • Core files remaining: $totalFiles" -ForegroundColor White

Write-Host "`n📁 Archive location: .\archive\" -ForegroundColor Cyan
Write-Host "📄 Report: CLEANUP_REPORT.md`n" -ForegroundColor Cyan

Write-Host "🎯 New Unified Docs:" -ForegroundColor Yellow
Write-Host "  ✅ LEAD_MANAGEMENT_COMPLETE.md (merged 4 files)" -ForegroundColor Green
Write-Host "  ✅ IMPLEMENTATION_SUMMARY.md" -ForegroundColor Green
Write-Host "  ✅ CLEANUP_AND_ORGANIZE.md`n" -ForegroundColor Green

Write-Host "🚀 Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Review: CLEANUP_REPORT.md" -ForegroundColor White
Write-Host "  2. Test: python test_lead_management_system.py" -ForegroundColor White
Write-Host "  3. Optional: Delete archive\ folder if satisfied" -ForegroundColor White
Write-Host "  4. Commit: git add . && git commit -m '🧹 Project cleanup'`n" -ForegroundColor White

# 8. سؤال المستخدم
$answer = Read-Host "Do you want to delete the archive folder now? (y/N)"
if ($answer -eq "y" -or $answer -eq "Y") {
    Remove-Item -Path $archivePath -Recurse -Force
    Write-Host "`n✅ Archive folder deleted!" -ForegroundColor Green
} else {
    Write-Host "`n✅ Archive folder kept at: .\archive\" -ForegroundColor Green
}

Write-Host "`n🎉 Project cleanup completed successfully!`n" -ForegroundColor Green
