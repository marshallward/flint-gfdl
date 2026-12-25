program count
  use flint_source, only: source_file, metrics
  implicit none
  type(source_file) :: file
  type(metrics) :: stats
  logical :: ok

  call file%load('src/parameterizations/lateral/MOM_hor_visc.F90', ok)
  if (.not. ok) error stop
  call file%statistics(stats, extended=.true.)
  print '(i0,a)', stats%statements, ' statements'
end program
